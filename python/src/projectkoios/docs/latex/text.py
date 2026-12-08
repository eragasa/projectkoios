"""Deterministic rendering helpers for semantic documents."""

from __future__ import annotations

from projectkoios.docs.inline_math import inline_equation_parts

_TEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "#": r"\#",
    "%": r"\%",
    "&": r"\&",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
}


def text_with_inline_equations_to_tex(value: str) -> str:
    """Escape prose while preserving inline equations delimited by `$...$`."""
    rendered: list[str] = []
    for index, part in enumerate(inline_equation_parts(value)):
        if index % 2:
            rendered.extend(("$", part, "$"))
        else:
            rendered.append(
                "".join(
                    _TEX_ESCAPES.get(character, character) for character in part
                )
            )
    return "".join(rendered)
