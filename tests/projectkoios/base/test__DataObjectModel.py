"""Class-owned contracts for ``DataObjectModel``.

These routine software-verification tests establish its exact structural role
using one representative immutable value. They do not establish serialization
or persistence behavior.
"""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.base import DataObject, DataObjectModel


@dataclass(frozen=True, slots=True)
class _ExampleModel(DataObjectModel):
    """Supply one immutable concrete model for structural testing."""

    value: int


class TestDataObjectModel:
    """Own evidence for the immutable DataObject classification boundary."""

    def test__inheritance__classifies_immutable_data_object(self) -> None:
        """Classify a representative immutable record as both hierarchy roles.

        A frozen, slotted dataclass supplies complete concrete construction;
        Python ``isinstance`` relationships are the independent hierarchy
        oracle. Passing does not prove that every subclass is well designed.
        """

        model: _ExampleModel = _ExampleModel(value=3)

        assert isinstance(model, DataObjectModel)
        assert isinstance(model, DataObject)
        assert model.value == 3
