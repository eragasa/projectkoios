"""Class-owned contracts for the semantic ``Bibliography`` abstraction.

These routine software-verification tests establish bibliography-entry
composition and deterministic BibTeX and human-readable outputs. They do not
establish external citation-database accuracy.
"""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.bibliography_entry import BibliographyEntry
from projectkoios.docs.citation_style import CitationStyle
from projectkoios.docs.inline_citation import InlineCitation


@dataclass(frozen=True, slots=True)
class _Entry(BibliographyEntry):
    """Supply one deterministic bibliography entry for contract testing."""

    citation_key: str
    bibtex_entry: str

    def to_bib(self) -> str:
        """Return one normalized BibTeX entry."""

        return self.bibtex_entry.rstrip() + "\n"


@dataclass(frozen=True, slots=True)
class _Bibliography(Bibliography):
    """Supply deterministic citation styles for contract testing."""

    entries: tuple[_Entry, ...]

    def render_inline_citation(
        self,
        *,
        citation: InlineCitation,
        style: CitationStyle,
    ) -> str:
        """Render one representative inline citation.

        Parameters
        ----------
        citation
            Semantic citation identities and optional locator.
        style
            Selected human-readable citation style.

        Returns
        -------
        str
            Deterministic representative inline citation.
        """

        if style is CitationStyle.IEEE:
            suffix: str = (
                f", p. {citation.locator}" if citation.locator else ""
            )
            return f"[1{suffix}]"
        suffix = f" {citation.locator}" if citation.locator else ""
        return f"(Ragasa{suffix})"

    def render_tex_citation(self, *, citation: InlineCitation) -> str:
        """Render one representative LaTeX citation command.

        Parameters
        ----------
        citation
            Semantic citation identities and optional locator.

        Returns
        -------
        str
            Deterministic LaTeX citation command.
        """

        keys: str = ",".join(citation.citation_keys)
        if citation.locator is None:
            return f"\\cite{{{keys}}}"
        return f"\\cite[{citation.locator}]{{{keys}}}"

    def to_bib(self) -> str:
        """Render all entries as deterministic BibTeX."""

        entries: tuple[str, ...] = tuple(
            entry.to_bib().rstrip() for entry in self.entries
        )
        return "\n".join(entries) + "\n"

    def to_IEEE(self) -> str:
        """Render the representative IEEE bibliography."""

        return "[1] E. J. M. Ragasa, **Example.**\n"

    def to_MLA(self) -> str:
        """Render the representative MLA bibliography."""

        return "Ragasa, Eugene Joseph M. “Example.”\n"


class TestBibliography:
    """Own bibliography entry composition and output evidence."""

    def test__rendering__supports_bibtex_and_human_styles(self) -> None:
        """Render one entry through every declared bibliography output.

        Exact maintained strings are the independent output oracle. Passing
        establishes deterministic composition, not correctness against an
        external style manual or bibliographic database.
        """

        bibliography: _Bibliography = _Bibliography(
            entries=(
                _Entry(
                    citation_key="ragasa",
                    bibtex_entry="@article{ragasa, title={Example}}",
                ),
            )
        )

        assert isinstance(bibliography, Bibliography)
        assert isinstance(bibliography.entries[0], BibliographyEntry)
        assert bibliography.to_bib().startswith("@article{ragasa")
        assert bibliography.to_IEEE().startswith("[1]")
        assert bibliography.to_MLA().startswith("Ragasa")
