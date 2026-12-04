"""Contracts for recursive semantic and format-specialized sections."""

from __future__ import annotations

from projectkoios.docs.base.section import BaseSection
from projectkoios.docs.equation import Equation
from projectkoios.docs.latex.section import TexSection
from projectkoios.docs.md.section import MarkdownSection
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import Section


def test__Section__keeps_subsection_as_ordered_nested_block() -> None:
    subsection = Section(
        title="Nested",
        content=(Paragraph(parts=("Inline $k^2$ text.",)),),
    )
    section = Section(
        title="Methods",
        content=(
            Paragraph(parts=("Introductory prose.",)),
            Equation(expression=r"E = mc^2", label="eq:energy"),
            subsection,
        ),
    )

    assert isinstance(section, BaseSection)
    assert isinstance(section.content[2], BaseSection)

    markdown = section.to_md()
    latex = section.to_tex()

    assert isinstance(markdown, MarkdownSection)
    assert isinstance(markdown, Section)
    assert isinstance(latex, TexSection)
    assert isinstance(latex, Section)
    assert markdown.render() == (
        "## Methods\n\n"
        "Introductory prose.\n\n"
        "$$\nE = mc^2\n\\label{eq:energy}\n$$\n\n"
        "### Nested\n\n"
        "Inline $k^2$ text.\n"
    )
    assert latex.render() == (
        "\\section{Methods}\n\n"
        "Introductory prose.\n\n"
        "\\begin{equation}\n"
        "E = mc^2\n"
        "\\label{eq:energy}\n"
        "\\end{equation}\n\n"
        "\\subsection{Nested}\n\n"
        "Inline $k^2$ text.\n"
    )
