"""Closed semantic-document rendering targets."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class DocumentRendererType(StrWireEnum):
    """Identify one presentation derived from a semantic document."""

    MARKDOWN = "markdown"
    LATEX = "latex"
