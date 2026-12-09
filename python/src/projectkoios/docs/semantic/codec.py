"""Typed mapping boundary for semantic-document records."""

from __future__ import annotations

import types
from collections.abc import Mapping
from dataclasses import Field, fields, is_dataclass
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


class SemanticRecordCodec:
    """Encode and decode the closed semantic-document record inventory.

    Notes
    -----
    The codec is deliberately fail-closed. Supported annotations are handled
    by an ordered sieve; unknown annotations, recursive aliases, and unlisted
    record families raise rather than silently degrading to untyped values.
    """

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

        Raises
        ------
        TypeError
            If ``value`` is not a dataclass instance or contains an unsupported
            field value.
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

        Raises
        ------
        TypeError
            If the mapping or an encoded value does not match the closed
            annotation inventory.
        ValueError
            If the field set, literal value, fixed tuple length, or concrete
            record invariant differs from the contract.
        """

        if not isinstance(values, Mapping):
            raise TypeError("semantic record values must be a mapping")
        hints: dict[str, object] = get_type_hints(
            record_type,
            include_extras=True,
        )
        # ``record_type`` is runtime-checked by the concrete SemanticRecord
        # boundary; dataclasses typing cannot express that generic intersection.
        record_fields: tuple[Field[object], ...] = tuple(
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
        """Return one serializable semantic field value.

        Parameters
        ----------
        value
            Candidate scalar, enum, tuple, semantic record, or Task record.

        Returns
        -------
        SerializableValue
            JSON-compatible value or typed semantic record accepted by the
            shared serialization boundary.

        Raises
        ------
        TypeError
            If the value belongs to no supported family.
        """

        # Order matters: enums must be converted before generic scalar checks,
        # and semantic records must retain their typed-record boundary.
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
        """Decode one field through the ordered annotation sieve.

        Parameters
        ----------
        annotation
            Resolved field annotation to enforce.
        value
            JSON-compatible encoded value.
        aliases
            Type aliases already expanded on the active path.

        Returns
        -------
        object
            Value reconstructed to the exact annotated runtime type.

        Raises
        ------
        TypeError
            If the annotation is unsupported, recursively aliased, or the
            encoded value has an incompatible runtime type.
        ValueError
            If a literal, enum, tuple length, or nested record invariant
            differs from the annotation contract.
        """

        # Alias tracking is path-local so nonrecursive aliases remain usable
        # while recursive aliases fail deterministically.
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
            # Discriminated semantic unions avoid trial-order dependence when
            # a mapping carries an explicit record-family identity.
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
        # Canonical Task records are the only non-semantic dataclass family in
        # the algebra; each is reconstructed through its public owner method.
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

        Raises
        ------
        TypeError
            If ``value`` is not a mapping with exact string keys.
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
