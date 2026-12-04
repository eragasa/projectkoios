"""Supported deterministic semantic-document output formats."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class DocumentFormat(StrWireEnum):
    """Select one exact semantic-document projection."""

    JSON = "json"
    MARKDOWN = "markdown"
    TEX = "tex"
