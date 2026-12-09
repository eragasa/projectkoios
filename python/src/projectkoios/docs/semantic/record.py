"""Abstract serialization boundary for semantic-document records."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Self

from projectkoios.docs.base.record import BaseRecord
from projectkoios.serialization.typed_values import SerializableValue

from .codec import SemanticRecordCodec


class SemanticRecord(BaseRecord, ABC):
    """Define shared serialization and validation for semantic records.

    Notes
    -----
    Concrete records provide a stable discriminator through
    :meth:`record_type`. Mapping reconstruction is closed over the semantic
    inventory implemented by :class:`SemanticRecordCodec`.
    """

    __slots__ = ()

    @classmethod
    @abstractmethod
    def record_type(cls) -> str:
        """Return the stable semantic record-family label.

        Returns
        -------
        str
            Exact wire discriminator owned by the concrete record class.
        """

    @staticmethod
    def _validate_text(
        value: str,
        *,
        name: str,
        maximum: int = 16_384,
    ) -> None:
        """Validate one bounded, nonempty text field.

        Parameters
        ----------
        value
            Candidate text value.
        name
            Field name used in validation diagnostics.
        maximum
            Maximum permitted character count.

        Raises
        ------
        ValueError
            If ``value`` is not nonempty text or exceeds ``maximum``.
        """
        if type(value) is not str or not value.strip():
            raise ValueError(f"{name} must be nonempty text")
        if len(value) > maximum:
            raise ValueError(f"{name} exceeds {maximum} characters")

    @classmethod
    def _validate_optional_text(
        cls,
        value: str | None,
        *,
        name: str,
        maximum: int = 16_384,
    ) -> None:
        """Validate optional bounded text when a value is present.

        Parameters
        ----------
        value
            Candidate text value or ``None``.
        name
            Field name used in validation diagnostics.
        maximum
            Maximum permitted character count.

        Raises
        ------
        ValueError
            If a present value is empty or exceeds ``maximum``.
        """
        if value is not None:
            cls._validate_text(value=value, name=name, maximum=maximum)

    @staticmethod
    def _validate_tuple(
        value: tuple[object, ...],
        *,
        name: str,
        maximum: int,
        allow_empty: bool = True,
    ) -> None:
        """Validate tuple representation, cardinality, and emptiness.

        Parameters
        ----------
        value
            Candidate tuple value.
        name
            Field name used in validation diagnostics.
        maximum
            Maximum permitted item count.
        allow_empty
            Whether the empty tuple is valid.

        Raises
        ------
        TypeError
            If ``value`` is not an exact built-in tuple.
        ValueError
            If emptiness is forbidden or the tuple exceeds ``maximum``.
        """
        if type(value) is not tuple:
            raise TypeError(f"{name} must be a tuple")
        if not allow_empty and not value:
            raise ValueError(f"{name} must not be empty")
        if len(value) > maximum:
            raise ValueError(f"{name} exceeds {maximum} items")

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact presentation-neutral semantic mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            JSON-compatible field mapping with typed nested records.
        """

        return SemanticRecordCodec.encode(value=self)

    @classmethod
    def from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one semantic record from its exact public mapping.

        Parameters
        ----------
        values
            Exact JSON-compatible field mapping.

        Returns
        -------
        Self
            Validated concrete record instance.

        Raises
        ------
        TypeError
            If the mapping or one of its values does not match the closed
            annotation contract.
        ValueError
            If required fields, discriminators, or correlated invariants are
            invalid.
        """

        return SemanticRecordCodec.decode(
            record_type=cls,
            values=values,
        )
