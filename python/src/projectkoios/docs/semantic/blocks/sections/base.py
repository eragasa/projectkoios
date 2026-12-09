"""Abstract boundary shared by semantic document sections."""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass, field

from ...bibliographies.bibliography import Bibliography
from ...record import SemanticRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class BaseDocumentSection(SemanticRecord, ABC):
    """Own identity and title invariants shared by section families.

    Attributes
    ----------
    id
        Stable section identity within the owning document.
    title
        Nonempty human-readable section title.
    bibliography
        Optional local bibliography available to the section subtree.

    Notes
    -----
    This abstract class is a specialization boundary and does not define a
    wire discriminator or section-content inventory.
    """

    id: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 512}}
    )
    title: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 4096}}
    )
    bibliography: Bibliography | None = None

    def __post_init__(self) -> None:
        """Validate shared section identity, title, and bibliography state.

        Raises
        ------
        TypeError
            If ``bibliography`` is neither a :class:`Bibliography` nor
            ``None``.
        ValueError
            If identity or title text is empty or exceeds its bound.
        """

        super().__post_init__()
        self._validate_text(value=self.id, name="id", maximum=512)
        self._validate_text(value=self.title, name="title", maximum=4096)
        if (
            self.bibliography is not None
            and type(self.bibliography) is not Bibliography
        ):
            raise TypeError("bibliography must be a Bibliography or None")
