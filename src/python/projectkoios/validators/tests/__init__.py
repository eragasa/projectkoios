"""Python test validation contracts."""

from __future__ import annotations

from importlib import import_module
from types import ModuleType

_class_module: ModuleType = import_module("projectkoios.validators.tests.class")

PythonTestFileNameViolation = _class_module.PythonTestFileNameViolation
ValidatePythonTestFileNames = _class_module.ValidatePythonTestFileNames
ValidatePythonTestFileNamesRequest = (
    _class_module.ValidatePythonTestFileNamesRequest
)
ValidatePythonTestFileNamesResult = (
    _class_module.ValidatePythonTestFileNamesResult
)

__all__: tuple[str, ...] = (
    "PythonTestFileNameViolation",
    "ValidatePythonTestFileNames",
    "ValidatePythonTestFileNamesRequest",
    "ValidatePythonTestFileNamesResult",
)
