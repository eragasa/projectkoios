"""Explicit metadata for deprecated document compatibility surfaces."""

from __future__ import annotations

from collections.abc import Callable


def deprecated_document_surface[ClassT: type[object]](
    *,
    replacement: str,
) -> Callable[[ClassT], ClassT]:
    """Mark one legacy class without warning on owner-internal construction.

    The legacy document-family renderers still construct these values while
    consumers migrate. Runtime warning emission there would produce unbounded
    noise, so the marker is inspectable through ``__deprecated__`` and is
    paired with architecture and migration documentation.
    """

    message: str = f"Use {replacement}."

    def mark(class_type: ClassT) -> ClassT:
        # Generic class objects cannot declare decorator-added metadata.
        class_type.__deprecated__ = message  # type: ignore[attr-defined]
        return class_type

    return mark


def document_surface_deprecation(
    *,
    class_type: type[object],
) -> str | None:
    """Return the explicit deprecation message for one legacy class."""

    value: object | None = vars(class_type).get("__deprecated__")
    if type(value) is str:
        return value
    return None
