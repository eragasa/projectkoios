"""Contracts for the semantic task boundary."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.tasks.base import BaseTask


@dataclass(frozen=True, slots=True)
class _Task(BaseTask):
    value: str

    def to_json(self) -> bytes:
        return f'{{"value":"{self.value}"}}\n'.encode()

    @classmethod
    def from_json(cls, wire: bytes) -> _Task:
        if wire != b'{"value":"example"}\n':
            raise ValueError("unexpected wire value")
        return cls(value="example")


def test__BaseTask__supports_object_owned_json_round_trip() -> None:
    task = _Task(value="example")

    assert task.to_json() == b'{"value":"example"}\n'
    assert _Task.from_json(task.to_json()) == task
