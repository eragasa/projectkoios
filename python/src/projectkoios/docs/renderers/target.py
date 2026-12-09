"""Closed semantic-document rendering targets."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class DocumentRenderingTarget(StrWireEnum):
    """Identify one presentation target derived from a semantic document."""

    MARKDOWN = "markdown"
    LATEX = "latex"
