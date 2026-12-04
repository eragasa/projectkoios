"""Semantic document boundary associated with one task identity."""

from __future__ import annotations

from abc import ABC

from projectkoios.docs.base.document import BaseDocument
from projectkoios.tasks.base import BaseTask


class BaseTaskDocument[TaskT: BaseTask](BaseDocument, ABC):
    """Define a semantic document associated with one typed task family."""

    __slots__ = ()

    task_id: str
