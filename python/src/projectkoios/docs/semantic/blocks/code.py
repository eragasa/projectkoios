"""Semantic source-code block."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import ClassVar, Literal

from ..record import SemanticRecord

_LANGUAGE_PATTERN: re.Pattern[str] = re.compile(
    r"^[A-Za-z0-9][A-Za-z0-9_+.-]*$"
)


@dataclass(frozen=True, slots=True, kw_only=True)
class CodeBlock(SemanticRecord):
    """Retain source code without binding it to presentation markup.

    Attributes
    ----------
    type
        Stable ``code_block`` wire discriminator.
    source
        Exact source text, including significant whitespace.
    language
        Optional bounded language identifier used as presentation metadata.
    """

    JSON_TYPE: ClassVar[str] = "code_block"

    type: Literal["code_block"] = "code_block"

    source: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 1_000_000}}
    )
    language: str | None = field(
        default=None,
        metadata={
            "json_schema": {
                "pattern": "^[A-Za-z0-9][A-Za-z0-9_+.-]*$",
                "maxLength": 128,
            }
        },
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable code-block discriminator.

        Returns
        -------
        str
            Exact ``code_block`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate source text and optional language syntax.

        Raises
        ------
        ValueError
            If source is empty or too long, or if ``language`` is empty,
            malformed, or exceeds 128 characters.
        """

        super().__post_init__()
        if type(self.source) is not str or not self.source:
            raise ValueError("source must be nonempty text")
        if len(self.source) > 1_000_000:
            raise ValueError("source exceeds 1000000 characters")
        if self.language is not None and (
            type(self.language) is not str
            or _LANGUAGE_PATTERN.fullmatch(self.language) is None
        ):
            raise ValueError("language must be a syntax name or None")
