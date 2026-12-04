"""Contracts for bibliography bases and style-independent citations."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.bibliography_entry import BaseBibliographyEntry
from projectkoios.docs.base.inline_citation import BaseInlineCitation
from projectkoios.docs.base.paragraph import BaseParagraph
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.inline_citation import InlineCitation
from projectkoios.docs.paragraph import Paragraph


@dataclass(frozen=True, slots=True)
class _Entry(BaseBibliographyEntry):
    citation_key: str
    bibtex_entry: str

    def to_bib(self) -> str:
        return self.bibtex_entry.rstrip() + "\n"


@dataclass(frozen=True, slots=True)
class _Bibliography(BaseBibliography):
    entries: tuple[_Entry, ...]

    def render_inline_citation(
        self,
        *,
        citation: BaseInlineCitation,
        style: CitationStyle,
    ) -> str:
        if style is CitationStyle.IEEE:
            suffix = f", p. {citation.locator}" if citation.locator else ""
            return f"[1{suffix}]"
        suffix = f" {citation.locator}" if citation.locator else ""
        return f"(Ragasa{suffix})"

    def render_tex_citation(
        self,
        *,
        citation: BaseInlineCitation,
    ) -> str:
        keys = ",".join(citation.citation_keys)
        if citation.locator is None:
            return f"\\cite{{{keys}}}"
        return f"\\cite[{citation.locator}]{{{keys}}}"

    def to_bib(self) -> str:
        entries = (entry.to_bib().rstrip() for entry in self.entries)
        return "\n".join(entries) + "\n"

    def to_IEEE(self) -> str:
        return "[1] E. J. M. Ragasa, **Example.**\n"

    def to_MLA(self) -> str:
        return "Ragasa, Eugene Joseph M. “Example.”\n"


def _bibliography() -> _Bibliography:
    return _Bibliography(
        entries=(
            _Entry(
                citation_key="ragasa",
                bibtex_entry="@article{ragasa, title={Example}}",
            ),
        )
    )


def test__Bibliography__supports_bibtex_and_markdown_web_styles() -> None:
    bibliography = _bibliography()

    assert isinstance(bibliography, BaseBibliography)
    assert isinstance(bibliography.entries[0], BaseBibliographyEntry)
    assert bibliography.to_bib().startswith("@article{ragasa")
    assert bibliography.to_IEEE().startswith("[1]")
    assert bibliography.to_MLA().startswith("Ragasa")


def test__InlineCitation__renders_in_different_markdown_styles() -> None:
    bibliography = _bibliography()
    paragraph = Paragraph(
        parts=(
            "The result $E = mc^2$ follows from prior work ",
            InlineCitation(citation_keys=("ragasa",), locator="42"),
            ".",
        )
    )

    assert isinstance(paragraph, BaseParagraph)
    assert isinstance(paragraph.parts[1], BaseInlineCitation)
    assert (
        paragraph.to_md(
            bibliography=bibliography,
            citation_style=CitationStyle.IEEE,
        )
        == "The result $E = mc^2$ follows from prior work [1, p. 42].\n"
    )
    assert (
        paragraph.to_md(
            bibliography=bibliography,
            citation_style=CitationStyle.MLA,
        )
        == "The result $E = mc^2$ follows from prior work (Ragasa 42).\n"
    )
    assert paragraph.to_tex(bibliography=bibliography) == (
        "The result $E = mc^2$ follows from prior work \\cite[42]{ragasa}.\n"
    )
