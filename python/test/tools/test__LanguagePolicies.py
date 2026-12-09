"""Semantic checks for language code and testing policies."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

LANGUAGES: tuple[str, ...] = ("typescript", "rust", "mojo")


def _document(
    *,
    repository_root: Path,
    language: str,
    name: str,
) -> dict[str, object]:
    path: Path = repository_root / f"specs/json/policy/{language}/{name}.json"
    return cast(dict[str, object], json.loads(path.read_bytes()))


def _section_titles(*, document: dict[str, object]) -> list[str]:
    sections: list[dict[str, object]] = cast(
        list[dict[str, object]], document["sections"]
    )
    return [cast(str, section["title"]) for section in sections]


def test__code_policies__mirror_shared_python_policy_concepts(
    repository_root: Path,
) -> None:
    for language in LANGUAGES:
        document: dict[str, object] = _document(
            repository_root=repository_root,
            language=language,
            name="code",
        )
        titles: list[str] = _section_titles(document=document)
        text: str = json.dumps(document)

        assert titles[:5] == [
            "Purpose",
            "Scope",
            "Exclusions",
            "Precedence",
            "Object model",
        ]
        assert "Validation" in titles
        assert "Deferred" in titles
        assert "DataObjectActionRequest" in text
        assert "DataObjectActionizer" in text
        assert "DataObjectActionResult" in text
        assert "BaseObject" in text
        assert document["policy_version"] == "0.1.0"


def test__testing_policies__share_evidence_and_ownership_sections(
    repository_root: Path,
) -> None:
    expected: list[str] = [
        "Purpose",
        "Scope",
        "Exclusions",
        "Precedence",
        "Code policy",
        "Evidence classes",
        "Evidence profiles",
        "Module ownership",
        "Naming",
        "Test owner rules",
        "Helper rules",
        "Fixture rules",
        "Parameterization rules",
        "Oracle rules",
        "Acceptance rules",
        "Layering rules",
        "Negative test rules",
        "Stop conditions",
        "Tooling and validation",
        "Official guidance",
        "Deferred",
    ]

    for language in LANGUAGES:
        document: dict[str, object] = _document(
            repository_root=repository_root,
            language=language,
            name="testing",
        )

        assert _section_titles(document=document) == expected


def test__typescript_policy__requires_strict_typed_validation(
    repository_root: Path,
) -> None:
    code_policy: str = json.dumps(
        _document(
            repository_root=repository_root, language="typescript", name="code"
        )
    )
    testing_policy: str = json.dumps(
        _document(
            repository_root=repository_root,
            language="typescript",
            name="testing",
        )
    )

    assert "noUncheckedIndexedAccess" in code_policy
    assert "exactOptionalPropertyTypes" in code_policy
    assert "parserOptions.projectService" in code_policy
    assert "does not type-check tests" in testing_policy
    assert "accessible role and label queries" in testing_policy


def test__typescript_policy__reserves_mathematical_terminology(
    repository_root: Path,
) -> None:
    code_policy: str = json.dumps(
        _document(
            repository_root=repository_root,
            language="typescript",
            name="code",
        )
    )

    assert "Mathematical terminology in software names" in code_policy
    for term in (
        "projection",
        "vector",
        "tensor",
        "kernel",
        "manifold",
        "orthogonal",
        "scalar",
    ):
        assert term in code_policy
    for alternative in (
        "snapshot",
        "view model",
        "transport record",
        "mapping",
        "conversion",
        "selection",
        "transformation",
    ):
        assert alternative in code_policy
    assert "does not create a distinct semantic boundary" in code_policy
    assert "must not be used to avoid an ownership conflict" in code_policy


def test__rust_policy__bounds_unsafe_and_compile_fail_testing(
    repository_root: Path,
) -> None:
    code_policy: str = json.dumps(
        _document(repository_root=repository_root, language="rust", name="code")
    )
    testing_policy: str = json.dumps(
        _document(
            repository_root=repository_root, language="rust", name="testing"
        )
    )

    assert "SAFETY:" in code_policy
    assert "Safe Rust is the default" in code_policy
    assert "compile-fail" in testing_policy
    assert "rustdoc tests" in testing_policy


def test__mojo_policy__pins_toolchain_and_uses_testsuite(
    repository_root: Path,
) -> None:
    code_policy: str = json.dumps(
        _document(repository_root=repository_root, language="mojo", name="code")
    )
    testing_policy: str = json.dumps(
        _document(
            repository_root=repository_root, language="mojo", name="testing"
        )
    )

    assert "Pin the Mojo toolchain" in code_policy
    assert "TestSuite" in testing_policy
    assert "test_<owner>.mojo" in testing_policy
    assert "CPU pass does not establish accelerator" in testing_policy
