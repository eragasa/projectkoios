"""Supported semantic mathematical source notations."""

from __future__ import annotations

from projectkoios.serialization.enums import StrWireEnum


class MathNotation(StrWireEnum):
    """Identify the reviewed source notation retained for mathematics.

    Attributes
    ----------
    LATEX
        Opaque LaTeX mathematical source notation. Core semantic records do
        not parse or execute the expression.
    """

    LATEX = "latex"
