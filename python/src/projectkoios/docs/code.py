"""Semantic block of source code."""

from __future__ import annotations

import re
from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface

_LANGUAGE_PATTERN: re.Pattern[str] = re.compile(
    r"^[A-Za-z0-9][A-Za-z0-9_+.-]*$"
)


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.blocks.code.CodeBlock"
)
@dataclass(frozen=True, slots=True)
class CodeBlock(DataObjectModel):
    """Represent source code as one format-neutral document block."""

    source: str
    language: str | None = None

    def __post_init__(self) -> None:
        if type(self.source) is not str or not self.source:
            raise ValueError("code source must be a nonempty string")
        if self.language is not None and (
            type(self.language) is not str
            or _LANGUAGE_PATTERN.fullmatch(self.language) is None
        ):
            raise ValueError("code language must be a syntax name or None")

    def to_md(self) -> str:
        """Render a deterministic fenced Markdown code block."""
        longest_run: int = max(
            (len(match.group()) for match in re.finditer(r"`+", self.source)),
            default=0,
        )
        fence: str = "`" * max(3, longest_run + 1)
        language: str = self.language or ""
        body: str = (
            self.source if self.source.endswith("\n") else self.source + "\n"
        )
        return f"{fence}{language}\n{body}{fence}\n"

    def to_tex(self) -> str:
        """Render a deterministic LaTeX verbatim block."""
        if r"\end{verbatim}" in self.source:
            raise ValueError(
                "code source contains the LaTeX verbatim terminator"
            )
        body: str = (
            self.source if self.source.endswith("\n") else self.source + "\n"
        )
        return f"\\begin{{verbatim}}\n{body}\\end{{verbatim}}\n"
