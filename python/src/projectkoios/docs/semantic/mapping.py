"""Typed mapping boundary for semantic-document records."""

from __future__ import annotations

import types
from collections.abc import Mapping
from dataclasses import fields, is_dataclass
from typing import (
    Literal,
    TypeAliasType,
    get_args,
    get_origin,
    get_type_hints,
)

from projectkoios.serialization.enums import StrWireEnum
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceBinding,
    TaskSourceMaterial,
)


class SemanticRecordMapping:
    """Map the closed semantic-document inventory to typed record values."""

    __slots__ = ()

    @classmethod
    def encode(cls, *, value: object) -> Mapping[str, SerializableValue]:
        """Return one exact mapping for a semantic dataclass.

        Parameters
        ----------
        value
            Concrete semantic-record dataclass.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact field mapping. Tuple state is represented as JSON-compatible
            lists so model-first schemas describe the serialized shape.
        """

        if not is_dataclass(value) or isinstance(value, type):
            raise TypeError("semantic record must be a dataclass instance")
        return {
            item.name: cls._encode_value(value=getattr(value, item.name))
            for item in fields(value)
            if item.init
        }

    @classmethod
    def decode[RecordT](
        cls,
        *,
        record_type: type[RecordT],
        values: Mapping[str, SerializableValue],
    ) -> RecordT:
        """Reconstruct one exact semantic dataclass mapping.

        Parameters
        ----------
        record_type
            Concrete semantic-record type.
        values
            Exact field mapping.

        Returns
        -------
        RecordT
            Validated concrete record.
        """

        if not isinstance(values, Mapping):
            raise TypeError("semantic record values must be a mapping")
        hints: dict[str, object] = get_type_hints(
            record_type,
            include_extras=True,
        )
        # ``record_type`` is runtime-checked by the concrete SemanticRecord
        # boundary; dataclasses typing cannot express that generic intersection.
        record_fields = tuple(
            item
            for item in fields(record_type)  # type: ignore[arg-type]
            if item.init
        )
        expected: set[str] = {item.name for item in record_fields}
        if set(values) != expected:
            raise ValueError("semantic record fields do not match")
        arguments: dict[str, object] = {
            item.name: cls._decode_value(
                annotation=hints[item.name],
                value=values[item.name],
            )
            for item in record_fields
        }
        return record_type(**arguments)

    @classmethod
    def _encode_value(cls, *, value: object) -> SerializableValue:
        """Return one serializable semantic field value."""

        if isinstance(value, StrWireEnum):
            return value.to_wire()
        from projectkoios.docs.semantic.record import SemanticRecord

        if isinstance(value, SemanticRecord):
            return value
        if isinstance(
            value,
            (
                TaskSourceMaterial,
                TaskSourceBinding,
                DevelopmentTask,
                TaskDecompositionEdge,
                TaskDependencyEdge,
            ),
        ):
            return value.to_mapping()
        if type(value) is tuple:
            return [cls._encode_value(value=item) for item in value]
        if value is None:
            return None
        if type(value) is bool:
            return value
        if type(value) is int:
            return value
        if type(value) is float:
            return value
        if type(value) is str:
            return value
        raise TypeError(
            f"unsupported semantic field value: {type(value).__qualname__}"
        )

    @classmethod
    def _decode_value(
        cls,
        *,
        annotation: object,
        value: object,
        aliases: frozenset[TypeAliasType] = frozenset(),
    ) -> object:
        """Return one field value decoded through the closed annotation set."""

        if isinstance(annotation, TypeAliasType):
            if annotation in aliases:
                raise TypeError("recursive semantic aliases are unsupported")
            return cls._decode_value(
                annotation=annotation.__value__,
                value=value,
                aliases=aliases | {annotation},
            )
        if isinstance(annotation, type) and type(value) is annotation:
            return value
        origin: object = get_origin(annotation)
        arguments: tuple[object, ...] = get_args(annotation)
        if origin is Literal:
            if not any(
                type(value) is type(candidate) and value == candidate
                for candidate in arguments
            ):
                raise ValueError("semantic literal value differs")
            return value
        if origin is types.UnionType:
            if value is None and type(None) in arguments:
                return None
            candidates: tuple[object, ...] = tuple(
                item for item in arguments if item is not type(None)
            )
            if isinstance(value, Mapping) and value.get("type") is not None:
                discriminator: object = value["type"]
                for candidate in candidates:
                    if (
                        isinstance(candidate, type)
                        and getattr(candidate, "JSON_TYPE", None)
                        == discriminator
                    ):
                        return cls._decode_value(
                            annotation=candidate,
                            value=value,
                            aliases=aliases,
                        )
            failures: list[Exception] = []
            for candidate in candidates:
                try:
                    return cls._decode_value(
                        annotation=candidate,
                        value=value,
                        aliases=aliases,
                    )
                except (TypeError, ValueError) as error:
                    failures.append(error)
            raise TypeError("value does not match the semantic union") from (
                failures[-1] if failures else None
            )
        if origin is tuple:
            if type(value) is not list:
                raise TypeError("semantic tuple field must decode from a list")
            if len(arguments) == 2 and arguments[1] is Ellipsis:
                return tuple(
                    cls._decode_value(
                        annotation=arguments[0],
                        value=item,
                        aliases=aliases,
                    )
                    for item in value
                )
            if len(value) != len(arguments):
                raise ValueError("fixed semantic tuple length differs")
            return tuple(
                cls._decode_value(
                    annotation=item_type,
                    value=item,
                    aliases=aliases,
                )
                for item_type, item in zip(arguments, value, strict=True)
            )
        if isinstance(annotation, type) and issubclass(annotation, StrWireEnum):
            if type(value) is not str:
                raise TypeError("semantic enum wire value must be text")
            return annotation.from_wire(value)
        from projectkoios.docs.semantic.record import SemanticRecord

        if isinstance(annotation, type) and issubclass(
            annotation,
            SemanticRecord,
        ):
            semantic_mapping: Mapping[str, SerializableValue] = (
                cls._mapping_value(value=value)
            )
            return annotation.from_mapping(semantic_mapping)
        task_mapping: Mapping[str, SerializableValue] | None = (
            cls._mapping_value(value=value)
            if isinstance(value, Mapping)
            else None
        )
        if annotation is TaskSourceMaterial and task_mapping is not None:
            return TaskSourceMaterial.from_mapping(values=task_mapping)
        if annotation is TaskSourceBinding and task_mapping is not None:
            return TaskSourceBinding.from_mapping(values=task_mapping)
        if annotation is DevelopmentTask and task_mapping is not None:
            return DevelopmentTask.from_mapping(values=task_mapping)
        if annotation is TaskDecompositionEdge and task_mapping is not None:
            return TaskDecompositionEdge.from_mapping(values=task_mapping)
        if annotation is TaskDependencyEdge and task_mapping is not None:
            return TaskDependencyEdge.from_mapping(values=task_mapping)
        if annotation is type(None):
            if value is not None:
                raise TypeError("value must be None")
            return None
        for scalar_type in (bool, int, float, str):
            if annotation is not scalar_type:
                continue
            if type(value) is not scalar_type:
                raise TypeError(
                    f"semantic scalar must be {scalar_type.__name__}"
                )
            return value
        raise TypeError(f"unsupported semantic annotation: {annotation!r}")

    @staticmethod
    def _mapping_value(
        *,
        value: object,
    ) -> Mapping[str, SerializableValue]:
        """Return one exact string-keyed mapping value.

        Parameters
        ----------
        value
            Candidate decoded mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Validated mapping accepted by concrete reconstruction boundaries.
        """

        if not isinstance(value, Mapping) or not all(
            type(key) is str for key in value
        ):
            raise TypeError("nested semantic record must be a string mapping")
        result: dict[str, SerializableValue] = {}
        for key, member in value.items():
            if type(key) is not str:
                raise TypeError("nested semantic record keys must be strings")
            result[key] = member
        return result


__all__: tuple[str, ...] = ()
