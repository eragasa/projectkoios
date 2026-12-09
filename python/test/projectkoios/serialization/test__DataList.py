"""Contracts for immutable serialization list values."""

from __future__ import annotations

from typing import cast

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.serialization.lists import DataList


def test__DataList__preserves_order_and_sequence_behavior() -> None:
    values: DataList[str] = DataList(items=("first", "second", "third"))

    assert isinstance(values, DataObjectModel)
    assert len(values) == 3
    assert list(values) == ["first", "second", "third"]
    assert values[1] == "second"
    assert values[1:] == ("second", "third")


def test__DataList__requires_a_built_in_tuple() -> None:
    with pytest.raises(TypeError, match="built-in tuple"):
        DataList(items=cast(tuple[str, ...], ["value"]))
