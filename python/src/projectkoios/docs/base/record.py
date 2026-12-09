"""Abstract typed-record boundary for Project Koios documents."""

from __future__ import annotations

from abc import ABC

from projectkoios.base import DataObjectModel
from projectkoios.serialization.records import BaseTypedRecord


class BaseRecord(DataObjectModel, BaseTypedRecord, ABC):
    """Mark an abstract document record using typed serialization.

    Notes
    -----
    The class exists only as a specialization point. Concrete records provide
    represented dataclass state and public mapping reconstruction behavior.
    """

    __slots__ = ()
