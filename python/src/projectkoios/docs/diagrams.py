"""Semantic diagram boundary and Mermaid implementation."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.code import CodeBlock


@dataclass(frozen=True, slots=True)
class Diagram(DataObjectModel, ABC):
    """Represent one diagram independently of its concrete notation."""

    source: str

    def __post_init__(self) -> None:
        """Validate the notation-independent diagram source boundary."""
        if type(self.source) is not str or not self.source:
            raise ValueError("diagram source must be a nonempty string")

    @abstractmethod
    def to_md(self) -> str:
        """Render the concrete diagram notation as deterministic Markdown."""

    @abstractmethod
    def to_tex(self) -> str:
        """Render the diagram source as deterministic LaTeX content."""


@deprecated_document_surface(
    replacement="projectkoios.docs.semantic.documents.diagrams.diagram.Diagram"
)
@dataclass(frozen=True, slots=True)
class MermaidDiagram(Diagram):
    """Represent one Mermaid diagram as semantic source text."""

    def to_md(self) -> str:
        """Render the Mermaid source in a collision-safe Markdown fence."""
        block: CodeBlock = CodeBlock(
            source=self.source,
            language="mermaid",
        )
        return block.to_md()

    def to_tex(self) -> str:
        """Render Mermaid source in a deterministic verbatim environment."""
        block: CodeBlock = CodeBlock(
            source=self.source,
            language="mermaid",
        )
        return block.to_tex()
