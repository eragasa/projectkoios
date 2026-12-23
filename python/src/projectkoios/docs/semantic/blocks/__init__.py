"""Expose the narrow tagged-display semantic-block facade.

The package re-exports only the reviewed v2 display environment, numbering,
row, and aggregate records while other blocks remain module-owned imports.
"""

from .tagged_display_math import (
    DisplayMathEnvironment,
    DisplayMathRowNumbering,
    TaggedDisplayMath,
    TaggedDisplayMathRow,
)

__all__: tuple[str, ...] = (
    "DisplayMathEnvironment",
    "DisplayMathRowNumbering",
    "TaggedDisplayMath",
    "TaggedDisplayMathRow",
)
