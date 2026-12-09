"""Semantic diagram source."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.serialization.enums import StrWireEnum

from ..record import SemanticRecord


class DiagramNotation(StrWireEnum):
    """Identify supported semantic diagram source notations.

    Attributes
    ----------
    MERMAID
        Mermaid source notation.
    """

    MERMAID = "mermaid"


@dataclass(frozen=True, slots=True, kw_only=True)
class Diagram(SemanticRecord):
    """Retain diagram source independently of presentation rendering.

    Attributes
    ----------
    type
        Stable ``diagram`` wire discriminator.
    source
        Exact diagram source text.
    notation
        Closed notation identifying how the source is expressed.
    """

    JSON_TYPE: ClassVar[str] = "diagram"

    type: Literal["diagram"] = "diagram"

    source: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 1_000_000}}
    )
    notation: DiagramNotation

    @classmethod
    def record_type(cls) -> str:
        """Return the stable diagram discriminator.

        Returns
        -------
        str
            Exact ``diagram`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate diagram source and its closed notation.

        Raises
        ------
        TypeError
            If ``notation`` is not a :class:`DiagramNotation`.
        ValueError
            If ``source`` is empty or exceeds 1,000,000 characters.
        """

        super().__post_init__()
        self._validate_text(
            value=self.source,
            name="source",
            maximum=1_000_000,
        )
        if type(self.notation) is not DiagramNotation:
            raise TypeError("notation must be a DiagramNotation")
