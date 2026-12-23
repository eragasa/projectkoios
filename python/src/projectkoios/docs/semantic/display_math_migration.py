"""Explicit migration from v1 display mathematics to the v2 row contract."""

from __future__ import annotations

from .blocks.display_math import DisplayMath
from .blocks.tagged_display_math import (
    DisplayMathEnvironment,
    DisplayMathRowNumbering,
    TaggedDisplayMath,
    TaggedDisplayMathRow,
)


def migrate_display_math_v1_to_v2(
    *,
    value: DisplayMath,
    environment: DisplayMathEnvironment,
    visible_tag: str,
) -> TaggedDisplayMath:
    """Migrate one v1 value only with explicit equation and tag state.

    Parameters
    ----------
    value
        Exact v1 display value whose opaque content is retained.
    environment
        Explicit environment request; only ``equation`` is valid because v1
        contains no represented row structure.
    visible_tag
        Caller-supplied safe visible tag.

    Returns
    -------
    TaggedDisplayMath
        One-row v2 equation preserving every represented v1 field.

    Raises
    ------
    TypeError
        If ``value`` is not an exact v1 :class:`DisplayMath`.
    ValueError
        If the caller requests a multi-row environment or invalid tag state.

    Notes
    -----
    The function does not parse the expression, infer rows, sanitize retained
    labels, migrate collections, or mutate the v1 value.
    """

    if type(value) is not DisplayMath:
        raise TypeError("value must be an exact v1 DisplayMath")
    if environment is not DisplayMathEnvironment.EQUATION:
        raise ValueError("v1 migration supports only the equation environment")
    row: TaggedDisplayMathRow = TaggedDisplayMathRow(
        expression=value.expression,
        numbering=DisplayMathRowNumbering.TAGGED,
        visible_tag=visible_tag,
        label=value.label,
    )
    return TaggedDisplayMath(
        environment=environment,
        rows=(row,),
        notation=value.notation,
        math_profile_id=value.math_profile_id,
        source_references=value.source_references,
    )
