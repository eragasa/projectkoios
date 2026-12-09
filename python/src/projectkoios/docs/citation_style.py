"""Supported inline-citation and bibliography rendering styles."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class CitationStyle(StrWireEnum):
    """Select one exact human-readable citation style."""

    IEEE = "IEEE"
    MLA = "MLA"
