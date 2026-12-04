"""Portable semantic task boundary for Project Koios."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Self

from projectkoios.base import DataObjectModel


class BaseTask(DataObjectModel, ABC):
    """Define an immutable semantic task with canonical reconstruction.

    Notes
    -----
    A task represents domain state and invariants. It does not perform the
    represented work, authorize side effects, or own filesystem persistence.
    """

    __slots__ = ()

    @abstractmethod
    def to_json(self) -> bytes:
        """Serialize the complete task to canonical JSON.

        Returns
        -------
        bytes
            UTF-8 canonical JSON ending in exactly one newline.
        """

    @classmethod
    @abstractmethod
    def from_json(cls, wire: bytes) -> Self:
        """Reconstruct a complete task from canonical JSON.

        Parameters
        ----------
        wire
            Canonical JSON bytes produced by :meth:`to_json`.

        Returns
        -------
        BaseTask
            Validated concrete task instance.

        Raises
        ------
        TypeError
            The root value or one of its fields has an invalid runtime type.
        ValueError
            JSON syntax, schema identity, field identity, or a semantic task
            invariant is invalid.
        """
