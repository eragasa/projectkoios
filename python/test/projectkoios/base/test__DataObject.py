"""Class-owned contracts for ``DataObject``.

These routine software-verification tests establish only the abstract
struct-like boundary. They do not validate concrete domain invariants.
"""

from __future__ import annotations

import inspect

from projectkoios.base import DataObject


class TestDataObject:
    """Own evidence for the thin struct-like abstract boundary."""

    def test__abstraction__requires_complete_value_initialization(self) -> None:
        """Require concrete values to provide their complete initializer.

        Python ABC introspection is the independent structural oracle. Exact
        abstract-method equality excludes hidden lifecycle or framework hooks.
        Passing does not establish immutability or any concrete value shape.
        """

        assert inspect.isabstract(DataObject)
        assert DataObject.__abstractmethods__ == frozenset({"__init__"})
