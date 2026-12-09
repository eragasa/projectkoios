from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import cast

import jsonschema
import pytest


def _reject_duplicate_members(
    pairs: list[tuple[str, object]],
) -> dict[str, object]:
    result: dict[str, object] = {}
    name: str
    value: object
    for name, value in pairs:
        if name in result:
            raise ValueError(f"duplicate member {name}")
        result[name] = value
    return result


def _load_object(*, path: Path) -> dict[str, object]:
    return cast(
        dict[str, object],
        json.loads(
            path.read_bytes(),
            object_pairs_hook=_reject_duplicate_members,
        ),
    )


def _catalog_entries(*, repository_root: Path) -> list[dict[str, object]]:
    catalog: dict[str, object] = _load_object(
        path=repository_root / "schemas/catalog.json"
    )
    return cast(list[dict[str, object]], catalog["schemas"])


def _python_test_declaration_schema(
    *, repository_root: Path
) -> dict[str, object]:
    return _load_object(
        path=(
            repository_root
            / "schemas/arch/python-test-declaration/0.1.0.schema.json"
        )
    )


def _development_task_schema(*, repository_root: Path) -> dict[str, object]:
    return _load_object(
        path=(repository_root / "specs/json/tasks/schema/v0/schema.json")
    )


def _valid_development_task_document() -> dict[str, object]:
    parent_fields: dict[str, object] = {
        "inputs": [],
        "outputs": [],
        "changes": [],
        "acceptance": [],
        "non_goals": ["Execution authority."],
        "value": None,
        "estimated_size": None,
        "source_bindings": [
            {
                "source_id": "example-requirements",
                "source_label": "PARENT",
            }
        ],
    }
    leaf_fields: dict[str, object] = {
        "inputs": ["An accepted requirement."],
        "outputs": ["One bounded implementation artifact."],
        "changes": ["Implement the bounded requirement."],
        "acceptance": ["The declared check passes."],
        "non_goals": ["Publication."],
        "value": "risk-reduction",
        "estimated_size": "small",
        "source_bindings": [
            {
                "source_id": "example-requirements",
                "source_label": "LEAF",
            }
        ],
    }
    return {
        "$schema": (
            "https://projectkoios.com/specs/json/tasks/schema/v0/schema.json"
        ),
        "schema_version": 1,
        "document_id": "projectkoios.tasks.example",
        "document_version": "0.1.0",
        "status": "Draft",
        "title": "DevelopmentTask graph example",
        "purpose": "Demonstrate many-to-many structural decomposition.",
        "source_materials": [
            {
                "source_id": "example-requirements",
                "role": "requirements_source",
                "repository_path": "docs/candidates/example.md",
                "sha256": (
                    "00000000000000000000000000000000"
                    "00000000000000000000000000000000"
                ),
                "byte_count": 1,
            }
        ],
        "tasks": [
            {
                "task_id": "first-parent",
                "title": "First parent",
                "objective": "Group one bounded outcome.",
                **parent_fields,
            },
            {
                "task_id": "second-parent",
                "title": "Second parent",
                "objective": "Group another bounded outcome.",
                **parent_fields,
            },
            {
                "task_id": "shared-child",
                "title": "Shared child",
                "objective": "Contribute to both parent outcomes.",
                **leaf_fields,
            },
            {
                "task_id": "additional-child",
                "title": "Additional child",
                "objective": "Contribute to the first parent outcome.",
                **leaf_fields,
            },
        ],
        "decomposition_edges": [
            {
                "parent_task_id": "first-parent",
                "child_task_id": "shared-child",
                "contribution": "Contributes to the first parent outcome.",
            },
            {
                "parent_task_id": "second-parent",
                "child_task_id": "shared-child",
                "contribution": "Contributes to the second parent outcome.",
            },
            {
                "parent_task_id": "first-parent",
                "child_task_id": "additional-child",
                "contribution": "Completes the first parent outcome.",
            },
        ],
        "dependency_edges": [],
    }


def test__schema_catalog__identities_and_bytes_match_sources(
    repository_root: Path,
) -> None:
    seen_ids: set[str] = set()
    registered_paths: set[str] = set()
    entry: dict[str, object]
    for entry in _catalog_entries(repository_root=repository_root):
        schema_id: str = cast(str, entry["schema_id"])
        source_path: str = cast(str, entry["source_path"])
        expected_sha256: str = cast(str, entry["sha256"])
        expected_byte_count: int = cast(int, entry["byte_count"])
        source: Path = repository_root / source_path
        assert schema_id not in seen_ids
        assert source_path not in registered_paths
        assert source.is_file()
        assert not source.is_symlink()
        payload: bytes = source.read_bytes()
        schema: dict[str, object] = _load_object(path=source)
        assert schema["$id"] == schema_id
        assert hashlib.sha256(payload).hexdigest() == expected_sha256
        assert len(payload) == expected_byte_count
        jsonschema.Draft202012Validator.check_schema(schema)
        seen_ids.add(schema_id)
        registered_paths.add(source_path)


def test__schema_catalog__uses_named_ownership_families(
    repository_root: Path,
) -> None:
    owners: set[str] = {
        cast(str, entry["semantic_owner"])
        for entry in _catalog_entries(repository_root=repository_root)
    }

    assert owners == {"Architecture", "Documentation", "Policy", "Tasks"}


def test__schema_catalog__registers_every_schema_file(
    repository_root: Path,
) -> None:
    registered_paths: set[str] = {
        cast(str, entry["source_path"])
        for entry in _catalog_entries(repository_root=repository_root)
    }
    schema_paths: set[Path] = set(repository_root.rglob("*.schema.json")) | set(
        (repository_root / "specs/json").rglob("schema.json")
    )
    discovered_paths: set[str] = {
        path.relative_to(repository_root).as_posix()
        for path in schema_paths
        if ".venv" not in path.parts
    }

    assert registered_paths == discovered_paths


POLICY_DOCUMENTS: tuple[tuple[str, str], ...] = (
    (
        "specs/json/policy/schema/v0/schema.json",
        "specs/json/policy/policy.json",
    ),
    (
        "specs/json/policy/schema/v0/schema.json",
        "specs/json/policy/tasks/continuity-and-handoff.json",
    ),
    *(
        (
            "specs/json/policy/schema/v0/schema.json",
            f"specs/json/policy/{language}/{document}.json",
        )
        for language in ("python", "typescript", "rust", "mojo")
        for document in ("code", "testing")
    ),
)


@pytest.mark.parametrize(
    ("schema_path", "document_path"),
    POLICY_DOCUMENTS,
)
def test__policy_schema__accepts_authoritative_document(
    schema_path: str,
    document_path: str,
    repository_root: Path,
) -> None:
    schema: dict[str, object] = _load_object(path=repository_root / schema_path)
    document: dict[str, object] = _load_object(
        path=repository_root / document_path
    )

    jsonschema.Draft202012Validator(schema).validate(document)


@pytest.mark.parametrize(
    ("schema_path", "document_path"),
    POLICY_DOCUMENTS,
)
def test__policy_schema__rejects_unknown_root_field(
    schema_path: str,
    document_path: str,
    repository_root: Path,
) -> None:
    schema: dict[str, object] = _load_object(path=repository_root / schema_path)
    document: dict[str, object] = _load_object(
        path=repository_root / document_path
    )
    document["unknown"] = "prohibited"

    assert not jsonschema.Draft202012Validator(schema).is_valid(document)


@pytest.mark.parametrize(
    "fixture_name",
    (
        "valid-routine-evidence.json",
        "valid-claim-bearing-numerical.json",
        "valid-provider-contract.json",
        "valid-duration-regression.json",
    ),
)
def test__python_test_declaration_schema__accepts_valid_vectors(
    fixture_name: str,
    repository_root: Path,
) -> None:
    declaration: dict[str, object] = _load_object(
        path=(
            repository_root
            / "python/test/fixtures/schemas/arch/python-test-declaration"
            / fixture_name
        )
    )
    validator = jsonschema.Draft202012Validator(
        _python_test_declaration_schema(repository_root=repository_root)
    )

    validator.validate(declaration)


def test__python_test_declaration_schema__rejects_invalid_vectors(
    repository_root: Path,
) -> None:
    vector_document: dict[str, object] = _load_object(
        path=(
            repository_root
            / "python/test/fixtures/schemas/arch/python-test-declaration"
            / "invalid-vectors.json"
        )
    )
    vectors: list[dict[str, object]] = cast(
        list[dict[str, object]],
        vector_document["vectors"],
    )
    validator = jsonschema.Draft202012Validator(
        _python_test_declaration_schema(repository_root=repository_root)
    )
    vector: dict[str, object]
    for vector in vectors:
        base_fixture: str = cast(str, vector["base_fixture"])
        declaration: dict[str, object] = copy.deepcopy(
            _load_object(
                path=(
                    repository_root
                    / "python/test/fixtures/schemas/arch"
                    / "python-test-declaration"
                    / base_fixture
                )
            )
        )
        path: list[object] = cast(list[object], vector["path"])
        target: object = declaration
        part: object
        for part in path[:-1]:
            if type(part) is str and type(target) is dict:
                target = target[part]
            elif type(part) is int and type(target) is list:
                target = target[part]
            else:
                raise AssertionError("invalid conformance-vector path")
        final_part: object = path[-1]
        if type(final_part) is str and type(target) is dict:
            target[final_part] = vector["value"]
        elif type(final_part) is int and type(target) is list:
            target[final_part] = vector["value"]
        else:
            raise AssertionError("invalid conformance-vector target")
        errors: list[jsonschema.ValidationError] = list(
            validator.iter_errors(declaration)
        )

        assert errors, vector["case_id"]
        assert cast(str, vector["expected_keyword"]) in {
            error.validator for error in errors
        }, vector["case_id"]


def test__development_task_schema__accepts_many_to_many_structure(
    repository_root: Path,
) -> None:
    validator = jsonschema.Draft202012Validator(
        _development_task_schema(repository_root=repository_root)
    )

    assert validator.is_valid(_valid_development_task_document())


def test__development_task_schema__rejects_unknown_root_field(
    repository_root: Path,
) -> None:
    document: dict[str, object] = _valid_development_task_document()
    document["unknown"] = True
    validator = jsonschema.Draft202012Validator(
        _development_task_schema(repository_root=repository_root)
    )

    assert not validator.is_valid(document)
