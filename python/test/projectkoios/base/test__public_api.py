"""Package-API contracts for the thin base-object hierarchy.

These routine software-verification tests establish the exact public names and
absence of a public ``BaseObject`` class. They do not establish behavior of any
concrete domain model or operation.
"""

from __future__ import annotations

from projectkoios import base


class TestPublicApi:
    """Own evidence for the deliberate ``projectkoios.base`` public surface."""

    def test__exports__define_exact_hierarchy_without_base_object(self) -> None:
        """Expose only the five accepted abstract hierarchy symbols.

        The module-owned ``__all__`` tuple is the independent public-surface
        oracle. Exact equality rejects accidental compatibility aliases, while
        direct attribute inspection confirms that the architectural
        ``BaseObject`` classification did not become a Python class. Passing
        does not establish behavior of concrete subclasses.
        """

        assert base.__all__ == (
            "DataObject",
            "DataObjectActionRequest",
            "DataObjectActionResult",
            "DataObjectActionizer",
            "DataObjectModel",
        )
        assert not hasattr(base, "BaseObject")
