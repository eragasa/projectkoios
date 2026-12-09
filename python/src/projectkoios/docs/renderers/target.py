"""Closed semantic-document rendering targets."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class DocumentRenderingTarget(StrWireEnum):
    """Identify a presentation target derived from a semantic document.

    Attributes
    ----------
    MARKDOWN
        Portable Markdown text target.
    LATEX
        Standalone LaTeX source target.
    """

    MARKDOWN = "markdown"
    LATEX = "latex"
