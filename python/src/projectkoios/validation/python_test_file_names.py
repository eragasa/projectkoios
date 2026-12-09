"""Validate class-owned and artifact-owned Python test module names."""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

from projectkoios.base import (
    DataObjectActionizer,
    DataObjectActionRequest,
    DataObjectActionResult,
    DataObjectModel,
)

_CLASS_NAME_PATTERN = re.compile(r"^[A-Z][A-Za-z0-9]*$")
_SNAKE_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$")


@dataclass(frozen=True, slots=True, kw_only=True)
class PythonTestFileNameViolation(DataObjectModel):
    """Represent one deterministic test-module naming violation."""

    path: Path
    message: str

    def __post_init__(self) -> None:
        """Validate one repository path and nonempty diagnostic."""

        if not isinstance(self.path, Path):
            raise TypeError("path must be a Path")
        if type(self.message) is not str or not self.message:
            raise TypeError("message must be a nonempty string")


@dataclass(frozen=True, slots=True, kw_only=True)
class PythonTestFileNameValidationRequest(DataObjectActionRequest):
    """Request validation of an explicit immutable test-file inventory."""

    paths: tuple[Path, ...]

    def __post_init__(self) -> None:
        """Validate the explicit unique regular-file path inventory."""

        if not isinstance(self.paths, tuple):
            raise TypeError("paths must be a tuple")
        if not all(isinstance(path, Path) for path in self.paths):
            raise TypeError("paths must contain only Path values")
        if len(set(self.paths)) != len(self.paths):
            raise ValueError("paths must be unique")


@dataclass(frozen=True, slots=True, kw_only=True)
class PythonTestFileNameValidationResult(DataObjectActionResult):
    """Contain deterministic naming violations for one exact request."""

    request: PythonTestFileNameValidationRequest
    violations: tuple[PythonTestFileNameViolation, ...]

    def __post_init__(self) -> None:
        """Validate the correlated immutable result inventory."""

        if not isinstance(self.request, PythonTestFileNameValidationRequest):
            raise TypeError(
                "request must be PythonTestFileNameValidationRequest"
            )
        if not isinstance(self.violations, tuple) or not all(
            isinstance(violation, PythonTestFileNameViolation)
            for violation in self.violations
        ):
            raise TypeError(
                "violations must contain PythonTestFileNameViolation values"
            )

    @property
    def valid(self) -> bool:
        """Return whether every requested path satisfies the naming contract."""

        return not self.violations


class PythonTestFileNameValidator(
    DataObjectActionizer[
        PythonTestFileNameValidationRequest,
        PythonTestFileNameValidationResult,
    ]
):
    """Validate explicit Python test paths against their sole owner class."""

    __slots__ = ()

    def action(
        self,
        *,
        request: PythonTestFileNameValidationRequest,
    ) -> PythonTestFileNameValidationResult:
        """Return deterministic violations for every requested test file.

        Parameters
        ----------
        request
            Explicit test paths to validate without repository-wide discovery.

        Returns
        -------
        PythonTestFileNameValidationResult
            Correlated result sorted by path and diagnostic text.
        """

        if not isinstance(request, PythonTestFileNameValidationRequest):
            raise TypeError(
                "request must be PythonTestFileNameValidationRequest"
            )
        violations: list[PythonTestFileNameViolation] = []
        path: Path
        for path in sorted(
            request.paths, key=lambda candidate: candidate.as_posix()
        ):
            violations.extend(self._validate_path(path=path))
        return PythonTestFileNameValidationResult(
            request=request,
            violations=tuple(
                sorted(
                    violations,
                    key=lambda violation: (
                        violation.path.as_posix(),
                        violation.message,
                    ),
                )
            ),
        )

    def _validate_path(
        self,
        *,
        path: Path,
    ) -> tuple[PythonTestFileNameViolation, ...]:
        """Return all naming and owner violations for one exact file."""

        if not path.is_file() or path.is_symlink():
            return (
                PythonTestFileNameViolation(
                    path=path,
                    message="test path must be a regular non-symlink file",
                ),
            )
        if path.suffix != ".py":
            return (
                PythonTestFileNameViolation(
                    path=path,
                    message="test file must use the lowercase .py extension",
                ),
            )
        try:
            tree: ast.Module = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeError) as error:
            return (
                PythonTestFileNameViolation(
                    path=path,
                    message=f"test file must parse as UTF-8 Python: {error}",
                ),
            )

        file_name_issues: list[str] = self._file_name_issues(name=path.name)
        issues: list[str] = list(file_name_issues)
        owner_names: tuple[str, ...] = tuple(
            node.name
            for node in tree.body
            if isinstance(node, ast.ClassDef) and node.name.startswith("Test")
        )
        module_tests: tuple[str, ...] = tuple(
            node.name
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name.startswith("test")
        )
        if module_tests:
            issues.append("test functions must be methods on the owner class")
        if len(owner_names) != 1:
            issues.append(
                "test module must define exactly one Test owner class"
            )
        elif not file_name_issues:
            expected_owner: str = self._expected_owner(name=path.name)
            if owner_names[0] != expected_owner:
                issues.append(
                    "owner class must be "
                    f"{expected_owner}, got {owner_names[0]}"
                )
        return tuple(
            PythonTestFileNameViolation(path=path, message=issue)
            for issue in issues
        )

    def _file_name_issues(self, *, name: str) -> list[str]:
        """Return filename-only diagnostics for one basename."""

        if not name.startswith("test__") or not name.endswith(".py"):
            return ["test file must match test__<owner>.py"]
        segments: list[str] = name[:-3].split("__")
        if (
            len(segments) < 2
            or len(segments) > 4
            or any(not segment for segment in segments)
        ):
            return [
                "test file must match test__ClassName"
                "[__method_name[__slug_name]].py or test__artifact_name.py"
            ]
        owner: str = segments[1]
        if owner[0].isupper():
            if _CLASS_NAME_PATTERN.fullmatch(owner) is None:
                return ["class-owned filename must contain a class name"]
            optional: str
            for optional in segments[2:]:
                if _SNAKE_NAME_PATTERN.fullmatch(optional) is None:
                    return [
                        "method and slug filename segments must be snake_case"
                    ]
            return []
        if len(segments) != 2 or _SNAKE_NAME_PATTERN.fullmatch(owner) is None:
            return ["artifact-owned filename must be test__artifact_name.py"]
        return []

    def _expected_owner(self, *, name: str) -> str:
        """Return the sole owner class implied by one valid filename."""

        owner: str = name[:-3].split("__")[1]
        if owner[0].isupper():
            return f"Test{owner}"
        return "Test" + "".join(part.capitalize() for part in owner.split("_"))
