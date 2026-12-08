"""Class-owned contracts for ``DataObjectActionRequest``.

These routine software-verification tests establish the immutable request
classification. They do not authorize or execute an operation.
"""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass

from projectkoios.base import DataObjectActionRequest, DataObjectModel


@dataclass(frozen=True, slots=True)
class _ExampleRequest(DataObjectActionRequest):
    """Supply one complete immutable request for structural testing."""

    value: int


class TestDataObjectActionRequest:
    """Own evidence for the typed action-input classification."""

    def test__inheritance__is_exact_immutable_model_boundary(self) -> None:
        """Retain a complete request through the required model hierarchy.

        Direct superclass inspection and one frozen concrete record provide the
        independent structural oracle. Passing does not establish request
        adequacy for an untested operation.
        """

        request: _ExampleRequest = _ExampleRequest(value=4)

        assert DataObjectActionRequest.__bases__ == (DataObjectModel, ABC)
        assert isinstance(request, DataObjectModel)
        assert request.value == 4
