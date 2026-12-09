"""Class-owned contracts for semantic ``Paragraph`` rendering.

These routine software-verification tests establish inline citation delegation
and inline-math preservation. They do not validate external citation styles or
mathematical meaning.
"""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.bibliography_entry import BibliographyEntry
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.inline_citation import InlineCitation
from projectkoios.docs.paragraph import Paragraph


@dataclass(frozen=True, slots=True)
class _Entry(BibliographyEntry):
    """Supply one citation-keyed entry for paragraph testing."""

    citation_key: str

    def to_bib(self) -> str:
        """Return one compact representative BibTeX entry."""

        return f"@misc{{{self.citation_key}}}\n"


@dataclass(frozen=True, slots=True)
class _Bibliography(Bibliography):
    """Resolve one representative citation in two output families."""

    entries: tuple[_Entry, ...]

    def render_inline_citation(
        self,
        *,
        citation: InlineCitation,
        style: CitationStyle,
    ) -> str:
        """Render the citation in the selected representative style.

        Parameters
        ----------
        citation
            Semantic citation with an optional locator.
        style
            Selected human-readable style.

        Returns
        -------
        str
            Deterministic representative citation.
        """

        if style is CitationStyle.IEEE:
            return f"[1, p. {citation.locator}]"
        return f"(Ragasa {citation.locator})"

    def render_tex_citation(self, *, citation: InlineCitation) -> str:
        """Render the citation as a deterministic LaTeX command.

        Parameters
        ----------
        citation
            Semantic citation with an optional locator.

        Returns
        -------
        str
            Deterministic LaTeX citation command.
        """

        keys: str = ",".join(citation.citation_keys)
        return f"\\cite[{citation.locator}]{{{keys}}}"

    def to_bib(self) -> str:
        """Render all representative entries as BibTeX."""

        return "".join(entry.to_bib() for entry in self.entries)

    def to_IEEE(self) -> str:
        """Render the representative IEEE bibliography."""

        return "[1] Example.\n"

    def to_MLA(self) -> str:
        """Render the representative MLA bibliography."""

        return "Ragasa. Example.\n"


class TestParagraph:
    """Own inline-math and bibliography-delegation evidence."""

    def test__rendering__supports_citations_in_markdown_and_tex(self) -> None:
        """Render one citation without changing surrounding semantic text.

        Exact Markdown and LaTeX strings are the independent oracle. Passing
        establishes delegation and ordering, not external style correctness or
        the truth of the represented mathematical statement.
        """

        bibliography: _Bibliography = _Bibliography(
            entries=(_Entry(citation_key="ragasa"),)
        )
        paragraph: Paragraph = Paragraph(
            parts=(
                "The result $E = mc^2$ follows from prior work ",
                InlineCitation(citation_keys=("ragasa",), locator="42"),
                ".",
            )
        )

        assert isinstance(paragraph, DataObjectModel)
        assert paragraph.to_md(
            bibliography=bibliography,
            citation_style=CitationStyle.IEEE,
        ) == "The result $E = mc^2$ follows from prior work [1, p. 42].\n"
        assert paragraph.to_md(
            bibliography=bibliography,
            citation_style=CitationStyle.MLA,
        ) == "The result $E = mc^2$ follows from prior work (Ragasa 42).\n"
        assert paragraph.to_tex(bibliography=bibliography) == (
            "The result $E = mc^2$ follows from prior work "
            "\\cite[42]{ragasa}.\n"
        )
