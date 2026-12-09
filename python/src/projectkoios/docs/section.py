"""Universal recursive semantic document sections."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from projectkoios.base import DataObjectModel
from projectkoios.docs._compatibility import deprecated_document_surface
from projectkoios.docs.code import CodeBlock
from projectkoios.docs.diagrams import MermaidDiagram
from projectkoios.docs.equation import Equation
from projectkoios.docs.inline_math import inline_equation_parts
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.lists.numbered import NumberedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.tables import Table

if TYPE_CHECKING:
    from projectkoios.docs.latex.section import TexSection
    from projectkoios.docs.md.section import MarkdownSection


type DocumentSectionContent = (
    DocumentSection
    | Paragraph
    | Equation
    | BulletedList
    | NumberedList
    | Table[str]
    | CodeBlock
    | MermaidDiagram
)


@deprecated_document_surface(
    replacement=(
        "projectkoios.docs.semantic.documents.sections.section.DocumentSection"
    )
)
@dataclass(frozen=True, slots=True)
class DocumentSection(DataObjectModel):
    """Represent one universal recursive semantic document section.

    Parameters
    ----------
    title
        Human-readable nonempty title. Inline equations may use balanced
        ``$...$`` delimiters.
    content
        Ordered optional semantic blocks. Supported values are nested document
        sections, paragraphs, equations, bullet lists, numbered lists, tables,
        source-code blocks, and Mermaid diagrams.

    Notes
    -----
    A concrete document family may specialize this class and impose stricter
    content requirements. Any universal component may be absent; absence is
    represented by an empty immutable tuple rather than placeholder values.
    """

    title: str
    content: tuple[DocumentSectionContent, ...] = ()

    def __post_init__(self) -> None:
        """Validate the universal section title and content inventory.

        Raises
        ------
        TypeError
            ``content`` is not a built-in tuple or contains an unsupported
            semantic component.
        ValueError
            ``title`` is empty or contains malformed inline-equation syntax.
        """

        if type(self.title) is not str or not self.title.strip():
            raise ValueError("section title must be a nonempty string")
        inline_equation_parts(self.title)
        if type(self.content) is not tuple:
            raise TypeError("section content must be a built-in tuple")
        if not all(
            isinstance(
                item,
                (
                    DocumentSection,
                    Paragraph,
                    Equation,
                    BulletedList,
                    NumberedList,
                    Table,
                    CodeBlock,
                    MermaidDiagram,
                ),
            )
            for item in self.content
        ):
            raise TypeError(
                "section content must contain DocumentSection, Paragraph, "
                "Equation, BulletedList, NumberedList, Table, CodeBlock, or "
                "MermaidDiagram"
            )

    def to_md(self, *, heading_level: int = 2) -> MarkdownSection:
        """Create a Markdown-specialized copy of this section.

        Parameters
        ----------
        heading_level
            Positive Markdown heading level assigned to this section. Nested
            sections increment the level during rendering.

        Returns
        -------
        MarkdownSection
            Immutable Markdown specialization retaining the semantic tree.
        """

        from projectkoios.docs.md.section import MarkdownSection

        return MarkdownSection(
            content=self.content,
            heading_level=heading_level,
            title=self.title,
        )

    def to_tex(self, *, section_level: int = 0) -> TexSection:
        """Create a LaTeX-specialized copy of this section.

        Parameters
        ----------
        section_level
            Nonnegative zero-based LaTeX sectioning level assigned to this
            section. Nested sections increment the level during rendering.

        Returns
        -------
        TexSection
            Immutable LaTeX specialization retaining the semantic tree.
        """

        from projectkoios.docs.latex.section import TexSection

        return TexSection(
            content=self.content,
            section_level=section_level,
            title=self.title,
        )
