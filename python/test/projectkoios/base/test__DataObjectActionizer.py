"""Class-owned contracts for ``DataObjectActionizer``.

These routine software-verification tests establish its separate function-like
and typed request/result boundaries. They do not authorize external effects.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass

from projectkoios.base import (
    DataObject,
    DataObjectActionizer,
    DataObjectActionRequest,
    DataObjectActionResult,
)


@dataclass(frozen=True, slots=True)
class _ExampleRequest(DataObjectActionRequest):
    """Represent one complete input to the example action."""

    value: int


@dataclass(frozen=True, slots=True)
class _ExampleResult(DataObjectActionResult):
    """Represent one complete output from the example action."""

    doubled_value: int


class _ExampleActionizer(
    DataObjectActionizer[_ExampleRequest, _ExampleResult]
):
    """Implement one deterministic typed action for contract testing."""

    def action(self, *, request: _ExampleRequest) -> _ExampleResult:
        """Return twice the represented request value.

        Parameters
        ----------
        request
            Complete immutable input to the example operation.

        Returns
        -------
        _ExampleResult
            Immutable result containing twice the input value.
        """

        return _ExampleResult(doubled_value=2 * request.value)


class TestDataObjectActionizer:
    """Own evidence for the generic function-like operation boundary."""

    def test__action__maps_typed_request_to_typed_result(self) -> None:
        """Keep the actionizer separate from represented DataObject state.

        Python ABC and subclass inspection establish the structural boundary.
        Exact integer arithmetic supplies an independent result oracle for one
        representative implementation. Passing does not establish scheduling,
        retries, persistence, or side-effect authority.
        """

        actionizer: _ExampleActionizer = _ExampleActionizer()
        result: _ExampleResult = actionizer.action(
            request=_ExampleRequest(value=4)
        )

        assert inspect.isabstract(DataObjectActionizer)
        assert not issubclass(DataObjectActionizer, DataObject)
        assert result == _ExampleResult(doubled_value=8)
