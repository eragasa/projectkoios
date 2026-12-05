"""Class-owned contracts for ``DataObjectActionResult``.

These routine software-verification tests establish the immutable result
classification. They do not define workflow or error semantics.
"""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass

from projectkoios.base import DataObjectActionResult, DataObjectModel


@dataclass(frozen=True, slots=True)
class _ExampleResult(DataObjectActionResult):
    """Supply one complete immutable result for structural testing."""

    value: int


class TestDataObjectActionResult:
    """Own evidence for the typed action-result classification."""

    def test__inheritance__is_exact_immutable_model_boundary(self) -> None:
        """Retain a complete result through the required model hierarchy.

        Direct superclass inspection and one frozen concrete record provide the
        independent structural oracle. Passing does not establish transport,
        persistence, or workflow behavior.
        """

        result: _ExampleResult = _ExampleResult(value=8)

        assert DataObjectActionResult.__bases__ == (DataObjectModel, ABC)
        assert isinstance(result, DataObjectModel)
        assert result.value == 8
