"""Versioned tagged display-mathematics semantic records."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.serialization.enums import StrWireEnum

from ..math_notation import MathNotation
from ..record import SemanticRecord
from ..source_reference import SourceReference

_SAFE_TOKEN_PATTERN: re.Pattern[str] = re.compile(
    r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,511}"
)


class DisplayMathEnvironment(StrWireEnum):
    """Identify one reviewed tagged-display structural environment.

    Attributes
    ----------
    EQUATION
        Single-row equation environment.
    ALIGN
        One or more structurally represented alignment rows.
    GATHER
        One or more structurally represented gathered rows.
    """

    EQUATION = "equation"
    ALIGN = "align"
    GATHER = "gather"


class DisplayMathRowNumbering(StrWireEnum):
    """Identify whether one row has represented visible numbering.

    Attributes
    ----------
    TAGGED
        The row carries a required visible tag and optional label.
    SUPPRESSED
        The row carries neither a visible tag nor a label.
    """

    TAGGED = "tagged"
    SUPPRESSED = "suppressed"


@dataclass(frozen=True, slots=True, kw_only=True)
class TaggedDisplayMathRow(SemanticRecord):
    """Represent one opaque display row with explicit numbering state.

    Attributes
    ----------
    type
        Stable ``tagged_display_math_row`` wire discriminator.
    expression
        Nonempty opaque mathematical source retained without parsing.
    numbering
        Explicit tagged or suppressed row state.
    visible_tag
        Required safe token for a tagged row and ``None`` when suppressed.
    label
        Optional safe cross-reference label for a tagged row.
    """

    JSON_TYPE: ClassVar[str] = "tagged_display_math_row"

    type: Literal["tagged_display_math_row"] = "tagged_display_math_row"
    expression: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 262_144,
                "pattern": r"\S",
            }
        }
    )
    numbering: DisplayMathRowNumbering
    visible_tag: str | None = field(
        default=None,
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,511}$",
            }
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,511}$",
            }
        },
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable tagged-row discriminator.

        Returns
        -------
        str
            Exact ``tagged_display_math_row`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate opaque expression, safe tokens, and row correlations.

        Raises
        ------
        TypeError
            If a field differs from its exact annotated runtime type.
        ValueError
            If text or safe-token bounds fail, a tagged row omits its tag, or
            a suppressed row carries a tag or label.
        """

        super().__post_init__()
        self._validate_text(
            value=self.expression,
            name="expression",
            maximum=262_144,
        )
        for name, value in (
            ("visible_tag", self.visible_tag),
            ("label", self.label),
        ):
            if (
                value is not None
                and _SAFE_TOKEN_PATTERN.fullmatch(value) is None
            ):
                raise ValueError(f"{name} must be a safe display identifier")
        if self.numbering is DisplayMathRowNumbering.TAGGED:
            if self.visible_tag is None:
                raise ValueError("a tagged row must declare visible_tag")
            return
        if self.visible_tag is not None or self.label is not None:
            raise ValueError(
                "a suppressed row must not declare visible_tag or label"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class TaggedDisplayMath(SemanticRecord):
    """Represent structured tagged display mathematics without inference.

    Attributes
    ----------
    type
        Stable ``tagged_display_math`` wire discriminator.
    environment
        Explicit equation, align, or gather environment.
    rows
        Nonempty ordered tuple of exact represented rows.
    notation
        Reviewed opaque mathematical source notation.
    math_profile_id
        Nonempty owner-selected mathematical profile identity.
    source_references
        Evidence spans supporting the complete display.
    """

    JSON_TYPE: ClassVar[str] = "tagged_display_math"

    type: Literal["tagged_display_math"] = "tagged_display_math"
    environment: DisplayMathEnvironment
    rows: tuple[TaggedDisplayMathRow, ...] = field(
        metadata={"json_schema": {"minItems": 1, "maxItems": 4096}}
    )
    notation: MathNotation
    math_profile_id: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            }
        }
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable tagged-display discriminator.

        Returns
        -------
        str
            Exact ``tagged_display_math`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate rows, represented numbering, profile, and evidence.

        Raises
        ------
        TypeError
            If rows or source references contain unsupported concrete values.
        ValueError
            If row or text bounds fail, an equation is not one tagged row, or
            align or gather contains no tagged row.
        """

        super().__post_init__()
        self._validate_tuple(
            self.rows,
            name="rows",
            maximum=4096,
            allow_empty=False,
        )
        if any(type(row) is not TaggedDisplayMathRow for row in self.rows):
            raise TypeError("rows must contain TaggedDisplayMathRow values")
        tagged_row_count: int = sum(
            row.numbering is DisplayMathRowNumbering.TAGGED for row in self.rows
        )
        if self.environment is DisplayMathEnvironment.EQUATION:
            if len(self.rows) != 1 or tagged_row_count != 1:
                raise ValueError(
                    "equation displays must contain exactly one tagged row"
                )
        elif tagged_row_count == 0:
            raise ValueError(
                "align and gather displays must contain at least one tagged row"
            )
        self._validate_text(
            value=self.math_profile_id,
            name="math_profile_id",
            maximum=512,
        )
        self._validate_tuple(
            self.source_references,
            name="source_references",
            maximum=256,
        )
        if any(
            type(reference) is not SourceReference
            for reference in self.source_references
        ):
            raise TypeError(
                "source_references must contain SourceReference values"
            )
