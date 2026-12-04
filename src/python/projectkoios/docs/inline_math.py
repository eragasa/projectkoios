"""Format-neutral validation of `$...$` inline equation semantics."""

from __future__ import annotations


def inline_equation_parts(value: str) -> tuple[str, ...]:
    """Return alternating prose and equation parts after strict validation."""
    if type(value) is not str:
        raise TypeError("inline-equation content must be a string")
    parts = tuple(value.split("$"))
    if len(parts) % 2 == 0:
        raise ValueError("inline equations must use balanced $...$ delimiters")
    for index, part in enumerate(parts):
        if index % 2 and (not part or "\n" in part or "\r" in part):
            raise ValueError(
                "inline equations must be nonempty and single-line"
            )
    return parts
