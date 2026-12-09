"""Final typed-mapping and canonical JSON boundaries for immutable records."""

from __future__ import annotations

import math
import types
from abc import ABC, abstractmethod
from collections.abc import Callable, Mapping
from dataclasses import Field, fields, is_dataclass
from enum import Enum
from typing import (
    Literal,
    Self,
    TypeAliasType,
    Union,
    final,
    get_args,
    get_origin,
    get_type_hints,
)
from warnings import deprecated, warn

from projectkoios.base import DataObjectModel

from .mapping_json import (
    TypedJsonMappingDeserializer,
    TypedJsonMappingSerializer,
)
from .typed_values import SerializableValue


class BaseTypedRecord(ABC):
    """Enforce final dictionary and JSON boundaries for one typed record.

    Concrete records explicitly map a ``StrWireEnum`` with ``to_wire()``
    in ``_mapping`` and reconstruct it with ``from_wire()`` in public
    ``from_mapping()`` implementations. Enum conversion remains domain-owned
    while this base owns shared validation and canonical-JSON composition.
    """

    __slots__ = ()

    def __post_init__(self) -> None:
        """Validate initialized dataclass fields from resolved annotations.

        Concrete dataclass records call this method cooperatively before or
        after their owner-specific invariant checks. The base validates exact
        primitive and byte-storage types, the bounded recursive forms used by
        model-first JSON Schema generation, and nested concrete dataclasses.
        Derived ``init=False`` fields and domain correlations remain the
        concrete owner's responsibility.

        Raises
        ------
        TypeError
            The concrete record is not a dataclass, a field lacks a resolved
            annotation, an annotation form is unsupported, or a field value
            does not match its annotation.
        """

        if not is_dataclass(self):
            raise TypeError("BaseTypedRecord instances must be dataclasses")
        annotations: dict[str, object] = get_type_hints(
            type(self),
            include_extras=True,
        )
        item: Field[object]
        for item in fields(self):
            if not item.init:
                continue
            annotation: object | None = annotations.get(item.name)
            if annotation is None:
                raise TypeError(
                    f"field {type(self).__name__}.{item.name} lacks a type hint"
                )
            validator: _ValueValidator = _compile_annotation(
                annotation=annotation
            )
            if not validator(getattr(self, item.name)):
                raise TypeError(
                    f"field {type(self).__name__}.{item.name} "
                    f"must match {annotation!r}"
                )

    @abstractmethod
    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the concrete record's nested typed mapping.

        Ordinary string-mapped enums are represented by their exact built-in
        string wire values, not by implicit string inheritance.
        """

    @classmethod
    @deprecated(
        "Override public from_mapping(); the _from_mapping() hook is deprecated"
    )
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Support unmigrated concrete mapping decoders temporarily."""

        raise NotImplementedError(
            f"{cls.__name__} must implement public from_mapping()"
        )

    @final
    def to_dict(self) -> Mapping[str, SerializableValue]:
        """Return the concrete record as a typed mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Domain-owned field mapping before JSON normalization.

        Notes
        -----
        The returned values retain tuples and nested records. Concrete records
        map ``StrWireEnum`` members to stable built-in strings before this
        boundary. This method does not normalize typed values to JSON.
        """
        return self._mapping()

    @classmethod
    def from_mapping(cls, values: Mapping[str, SerializableValue]) -> Self:
        """Reconstruct a concrete record from one typed mapping.

        Parameters
        ----------
        values
            Domain field mapping after generic typed-value decoding.

        Returns
        -------
        Self
            Immutable validated concrete record.

        Raises
        ------
        TypeError
            ``values`` is not a mapping or contains a field with the wrong type.
        ValueError
            The field inventory or a correlated domain invariant is invalid.
        """
        if not isinstance(values, Mapping):
            raise TypeError("values must be a mapping")
        warn(
            "BaseTypedRecord._from_mapping() is deprecated; "
            "implement public from_mapping()",
            DeprecationWarning,
            stacklevel=2,
        )
        return cls._from_mapping(values)

    @classmethod
    @final
    def from_dict(cls, values: Mapping[str, SerializableValue]) -> Self:
        """Return :meth:`from_mapping` for the supported dictionary API.

        ``from_dict`` remains a supported compatibility name. It is not
        deprecated and accepts every value admitted by ``from_mapping``.
        """

        return cls.from_mapping(values)

    @final
    def to_json(self) -> bytes:
        """Serialize the record through the final generic JSON boundary.

        Returns
        -------
        bytes
            Canonical UTF-8 representation of :meth:`to_dict`.

        Notes
        -----
        Concrete records cannot override this method. Domain behavior remains in
        ``_mapping`` and generic normalization remains in the serializer.
        """
        return TypedJsonMappingSerializer().serialize(self.to_dict())

    @classmethod
    @final
    def from_json(cls, wire: bytes) -> Self:
        """Deserialize canonical JSON bytes and validate the concrete record.

        Parameters
        ----------
        wire
            Canonical typed JSON bytes.

        Returns
        -------
        Self
            Immutable reconstructed record.

        Raises
        ------
        TypeError
            The wire or a decoded field has the wrong type.
        ValueError
            Typed metadata or a concrete record invariant is invalid.
        """
        return cls.from_mapping(
            TypedJsonMappingDeserializer().deserialize(wire)
        )


type _ValueValidator = Callable[[object], bool]
type _AnnotationCompiler = Callable[[object], _ValueValidator | None]


def _compile_annotation(*, annotation: object) -> _ValueValidator:
    """Compile one supported annotation through the closed validator sieve."""

    compilers: tuple[_AnnotationCompiler, ...] = (
        _compile_type_alias,
        _compile_union,
        _compile_literal,
        _compile_list,
        _compile_tuple,
        _compile_enum,
        _compile_nested_model,
        _compile_primitive,
    )
    compiler: _AnnotationCompiler
    for compiler in compilers:
        validator: _ValueValidator | None = compiler(annotation)
        if validator is not None:
            return validator
    raise TypeError(f"unsupported BaseTypedRecord annotation: {annotation!r}")


def _compile_type_alias(annotation: object) -> _ValueValidator | None:
    """Compile one non-recursive PEP 695 alias through its resolved value."""

    if not isinstance(annotation, TypeAliasType):
        return None
    alias_value = annotation.__value__
    if _annotation_references_alias(
        annotation=alias_value,
        target=annotation,
        traversed=frozenset(),
    ):
        return None
    return _compile_annotation(annotation=alias_value)


def _annotation_references_alias(
    *,
    annotation: object,
    target: TypeAliasType,
    traversed: frozenset[int],
) -> bool:
    """Return whether an annotation graph recursively references one alias."""

    if annotation is target:
        return True
    annotation_identity = id(annotation)
    if annotation_identity in traversed:
        return False
    next_traversed = traversed | {annotation_identity}
    if isinstance(annotation, TypeAliasType):
        return _annotation_references_alias(
            annotation=annotation.__value__,
            target=target,
            traversed=next_traversed,
        )
    return any(
        _annotation_references_alias(
            annotation=argument,
            target=target,
            traversed=next_traversed,
        )
        for argument in get_args(annotation)
    )


def _compile_union(annotation: object) -> _ValueValidator | None:
    """Compile a union after recursively compiling every member."""

    if get_origin(annotation) not in {types.UnionType, Union}:
        return None
    arguments: tuple[object, ...] = get_args(annotation)
    if not arguments:
        raise TypeError("union annotations must contain member types")
    validators: tuple[_ValueValidator, ...] = tuple(
        _compile_annotation(annotation=argument) for argument in arguments
    )

    def validate(value: object) -> bool:
        return any(validator(value) for validator in validators)

    return validate


def _compile_literal(annotation: object) -> _ValueValidator | None:
    """Compile exact finite JSON-scalar Literal values."""

    if get_origin(annotation) is not Literal:
        return None
    literals: tuple[object, ...] = get_args(annotation)
    if not literals:
        raise TypeError("Literal annotations must contain values")
    literal: object
    for literal in literals:
        if literal is None or type(literal) in {bool, int, str}:
            continue
        if type(literal) is float and math.isfinite(literal):
            continue
        raise TypeError(
            f"unsupported BaseTypedRecord Literal value: {literal!r}"
        )

    def validate(value: object) -> bool:
        return any(
            type(value) is type(literal) and value == literal
            for literal in literals
        )

    return validate


def _compile_list(annotation: object) -> _ValueValidator | None:
    """Compile one exact built-in homogeneous list annotation."""

    if get_origin(annotation) is not list:
        return None
    arguments: tuple[object, ...] = get_args(annotation)
    if len(arguments) != 1:
        raise TypeError("list annotations require one item type")
    item_validator: _ValueValidator = _compile_annotation(
        annotation=arguments[0]
    )

    def validate(value: object) -> bool:
        return type(value) is list and all(
            item_validator(item) for item in value
        )

    return validate


def _compile_tuple(annotation: object) -> _ValueValidator | None:
    """Compile homogeneous, fixed, or empty exact tuple annotations."""

    if get_origin(annotation) is not tuple:
        return None
    arguments: tuple[object, ...] = get_args(annotation)
    if len(arguments) == 2 and arguments[1] is Ellipsis:
        item_validator: _ValueValidator = _compile_annotation(
            annotation=arguments[0]
        )

        def validate_homogeneous(value: object) -> bool:
            return type(value) is tuple and all(
                item_validator(item) for item in value
            )

        return validate_homogeneous
    item_validators: tuple[_ValueValidator, ...] = tuple(
        _compile_annotation(annotation=argument) for argument in arguments
    )

    def validate_fixed(value: object) -> bool:
        return (
            type(value) is tuple
            and len(value) == len(item_validators)
            and all(
                validator(item)
                for item, validator in zip(
                    value,
                    item_validators,
                    strict=True,
                )
            )
        )

    return validate_fixed


def _compile_enum(annotation: object) -> _ValueValidator | None:
    """Compile one exact finite scalar-valued Enum class."""

    if not isinstance(annotation, type) or not issubclass(annotation, Enum):
        return None
    member: Enum
    for member in annotation:
        member_value: object = member.value
        if member_value is None or type(member_value) in {bool, int, str}:
            continue
        if type(member_value) is float and math.isfinite(member_value):
            continue
        raise TypeError(
            "BaseTypedRecord Enum member values must be finite JSON scalars"
        )

    def validate(value: object) -> bool:
        return type(value) is annotation

    return validate


def _compile_nested_model(annotation: object) -> _ValueValidator | None:
    """Compile one nested model, typed record, or concrete dataclass."""

    if not isinstance(annotation, type):
        return None
    if issubclass(annotation, (DataObjectModel, BaseTypedRecord)):

        def validate_model(value: object) -> bool:
            return isinstance(value, annotation)

        return validate_model
    if not is_dataclass(annotation):
        return None

    def validate_dataclass(value: object) -> bool:
        return type(value) is annotation

    return validate_dataclass


def _compile_primitive(annotation: object) -> _ValueValidator | None:
    """Compile null or one exact built-in primitive type."""

    if annotation is type(None):

        def validate_none(value: object) -> bool:
            return value is None

        return validate_none
    if annotation not in {bool, int, float, str, bytes}:
        return None

    def validate(value: object) -> bool:
        return type(value) is annotation

    return validate
