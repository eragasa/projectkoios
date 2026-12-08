"""Class-owned contracts for ``PythonTestFileNameValidator``.

These routine software-verification tests exercise explicit isolated test files.
They do not authorize repository-wide legacy renames or validate test semantics.
"""

from __future__ import annotations

from pathlib import Path

from projectkoios.validation import (
    PythonTestFileNameValidationRequest,
    PythonTestFileNameValidationResult,
    PythonTestFileNameValidator,
)


class TestPythonTestFileNameValidator:
    """Own filename-to-owner validation for Python test modules."""

    def test__action__accepts_optional_method_and_slug_segments(
        self,
        *,
        tmp_path: Path,
    ) -> None:
        """Accept class-owned names with optional method and slug segments.

        Parameters
        ----------
        tmp_path
            Isolated temporary directory supplied by pytest.

        Four fixed files cover the shortest class-owned form, optional method,
        optional method plus slug, and artifact-owned form. The corresponding
        sole owner class is the independent name oracle. Passing does not prove
        directory mirroring or test-method naming.
        """

        files: dict[str, str] = {
            "test__Example.py": "class TestExample:\n    pass\n",
            "test__Example__action.py": "class TestExample:\n    pass\n",
            "test__Example__action__failure_case.py": (
                "class TestExample:\n    pass\n"
            ),
            "test__wire_contract.py": "class TestWireContract:\n    pass\n",
        }
        paths: list[Path] = []
        name: str
        source: str
        for name, source in files.items():
            path: Path = tmp_path / name
            path.write_text(source, encoding="utf-8")
            paths.append(path)
        request: PythonTestFileNameValidationRequest = (
            PythonTestFileNameValidationRequest(paths=tuple(paths))
        )

        result: PythonTestFileNameValidationResult = (
            PythonTestFileNameValidator().action(request=request)
        )

        assert result.valid
        assert result.violations == ()

    def test__action__rejects_owner_mismatch_and_module_level_tests(
        self,
        *,
        tmp_path: Path,
    ) -> None:
        """Reject a mismatched owner and a free test function.

        Parameters
        ----------
        tmp_path
            Isolated temporary directory supplied by pytest.

        The filename requires TestExample while the syntax tree declares
        TestOther plus synchronous and asynchronous module-level collected
        tests. Exact diagnostics prove both independent naming requirements.
        Passing does not inspect methods nested inside the owner class.
        """

        path: Path = tmp_path / "test__Example__action__failure_case.py"
        path.write_text(
            "class TestOther:\n"
            "    pass\n\n"
            "def test_free():\n"
            "    pass\n\n"
            "async def test_async_free():\n"
            "    pass\n",
            encoding="utf-8",
        )
        request: PythonTestFileNameValidationRequest = (
            PythonTestFileNameValidationRequest(paths=(path,))
        )

        result: PythonTestFileNameValidationResult = (
            PythonTestFileNameValidator().action(request=request)
        )
        messages: set[str] = {
            violation.message for violation in result.violations
        }

        assert not result.valid
        assert messages == {
            "owner class must be TestExample, got TestOther",
            "test functions must be methods on the owner class",
        }
