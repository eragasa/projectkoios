"""Immutable ordered list primitive."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from typing import overload

from projectkoios.base import DataObjectModel


@dataclass(frozen=True, slots=True)
class DataList[ItemT](DataObjectModel, Sequence[ItemT]):
    """Represent one immutable ordered sequence of values."""

    items: tuple[ItemT, ...]

    def __post_init__(self) -> None:
        if type(self.items) is not tuple:
            raise TypeError("data list items must be a built-in tuple")

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self) -> Iterator[ItemT]:
        return iter(self.items)

    @overload
    def __getitem__(self, index: int) -> ItemT: ...

    @overload
    def __getitem__(self, index: slice) -> tuple[ItemT, ...]: ...

    def __getitem__(
        self,
        index: int | slice,
    ) -> ItemT | tuple[ItemT, ...]:
        return self.items[index]
