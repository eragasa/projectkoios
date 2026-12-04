"""Semantic inline citation independent of citation style."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.inline_citation import BaseInlineCitation


@dataclass(frozen=True, slots=True)
class InlineCitation(BaseInlineCitation):
    """Reference one or more bibliography entries at an optional locator."""

    citation_keys: tuple[str, ...]
    locator: str | None = None

    def __post_init__(self) -> None:
        if type(self.citation_keys) is not tuple or not self.citation_keys:
            raise ValueError("citation_keys must be a nonempty built-in tuple")
        observed: set[str] = set()
        for citation_key in self.citation_keys:
            if type(citation_key) is not str or not citation_key:
                raise ValueError("citation keys must be nonempty strings")
            if citation_key in observed:
                raise ValueError(f"duplicate citation key: {citation_key!r}")
            observed.add(citation_key)
        if self.locator is not None:
            if type(self.locator) is not str or not self.locator:
                raise ValueError("locator must be a nonempty string or None")
            if "\n" in self.locator or "\r" in self.locator:
                raise ValueError("locator must be a single line")
