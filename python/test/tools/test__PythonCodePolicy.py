"""Semantic and rendering checks for the Python code policy."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.policy.docs.renderer import PolicyDocumentRenderer
from projectkoios.policy.docs.validator import PolicyDocumentValidator

SOURCE_PATH: Path = Path("specs/json/policy/python/code.json")


class TestPythonCodePolicy:
    """Own the Python code-policy semantic and rendering evidence."""

    def _policy(
        self,
        *,
        repository_root: Path,
    ) -> dict[str, object]:
        source_path: Path = repository_root / SOURCE_PATH
        return cast(dict[str, object], json.loads(source_path.read_bytes()))

    def _sections(self, *, owner: dict[str, object]) -> list[dict[str, object]]:
        return cast(list[dict[str, object]], owner["sections"])

    def _section(
        self,
        *,
        owner: dict[str, object],
        title: str,
    ) -> dict[str, object]:
        for candidate in self._sections(owner=owner):
            if candidate["title"] == title:
                return candidate
            try:
                return self._section(owner=candidate, title=title)
            except KeyError:
                pass
        raise KeyError(title)

    def _blocks(self, *, owner: dict[str, object]) -> list[dict[str, object]]:
        return cast(list[dict[str, object]], owner["blocks"])

    def _bullet_items(self, *, owner: dict[str, object]) -> list[str]:
        block: dict[str, object] = next(
            block
            for block in self._blocks(owner=owner)
            if block["type"] == "bullet_list"
        )
        return cast(list[str], block["items"])

    def test__rendering__matches_authoritative_python_policy(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Verify configuration-derived rendering of the Python code policy.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying paths and schema.

        Notes
        -----
        Passing establishes an exact generated mirror of the authoritative
        policy source. It does not accept or release the Draft policy.
        """

        source_path: Path = repository_root / SOURCE_PATH
        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )
        validator = PolicyDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=source_path,
        )
        renderer = PolicyDocumentRenderer(
            repository_root=repository_root,
            validator=validator,
        )
        output_path, rendered = renderer.validated_rendering()
        assert output_path.read_bytes() == rendered

    def test__object_model__uses_exact_operation_taxonomy(
        self, repository_root: Path
    ) -> None:
        policy: dict[str, object] = self._policy(
            repository_root=repository_root
        )
        object_model: dict[str, object] = self._section(
            owner=policy,
            title="Object model",
        )
        text: str = json.dumps(object_model)

        assert "data_object_action_request" in text
        assert "data_object_actionizer" in text
        assert "data_object_action_result" in text
        assert "DataObjectActionResponse" not in text
        assert all(
            title in text
            for title in (
                "DataObject",
                "DataObjectActionRequest",
                "DataObjectActionizer",
                "DataObjectActionResult",
            )
        )

    def test__base_object__is_a_classification_without_a_public_base(
        self,
        repository_root: Path,
    ) -> None:
        policy: dict[str, object] = self._policy(
            repository_root=repository_root
        )
        classification: dict[str, object] = self._section(
            owner=policy,
            title="BaseObject classification",
        )
        text: str = json.dumps(classification)

        assert "BaseObject is the architecture classification" in text
        assert "`false`" in text
        assert "`DataObject`" in text
        assert "`DataObjectActionizer`" in text

    def test__public_abcs__have_the_exact_thin_hierarchy(
        self, repository_root: Path
    ) -> None:
        policy: dict[str, object] = self._policy(
            repository_root=repository_root
        )
        public_abcs: dict[str, object] = self._section(
            owner=policy,
            title="Public abstract classes",
        )
        text: str = json.dumps(public_abcs)

        assert "`projectkoios.base`" in text
        assert "`DataObject(ABC)`" in text
        assert "`DataObjectModel(DataObject, ABC)`" in text
        assert "DataObjectActionRequest(DataObjectModel, ABC)" in text
        assert "DataObjectActionResult(DataObjectModel, ABC)" in text
        assert "DataObjectActionizer[RequestT" in text

    def test__base_module_naming__distinguishes_class_roles(
        self, repository_root: Path
    ) -> None:
        policy: dict[str, object] = self._policy(
            repository_root=repository_root
        )
        section: dict[str, object] = self._section(
            owner=policy,
            title="Base classes and abstract classes",
        )

        assert self._bullet_items(owner=section) == [
            (
                "A `base` module primarily defines classes intended for "
                "specialization."
            ),
            (
                "An abstract class that exists only as a specialization "
                "point is named `BaseClassName`."
            ),
            (
                "An abstract class with its own semantic role is named "
                "`ClassName`."
            ),
            (
                "A concrete class is named `ClassName`, including when it "
                "supports specialization."
            ),
        ]

    def test__actionizer_naming__preserves_semantic_names_and_methods(
        self,
        repository_root: Path,
    ) -> None:
        text: str = json.dumps(
            self._section(
                owner=self._policy(repository_root=repository_root),
                title="Object-model rules",
            )
        )

        assert "not a mandatory concrete class-name suffix" in text
        assert "Composer, Processor, Reconciler, Executor" in text
        assert (
            "Coordinator, Assembler, Recognizer, Checker, and Ingester" in text
        )
        assert "intermediate FooActionizer" in text
        assert "one method delegating to the other" in text
        assert "Input renamed to Request" in text

    def test__helper_ownership__attaches_behavior_to_real_owners(
        self, repository_root: Path
    ) -> None:
        text: str = json.dumps(
            self._section(
                owner=self._policy(repository_root=repository_root),
                title="General rules",
            )
        )

        assert "belongs as an instance method" in text
        assert "module-level _helper functions" in text
        assert "MUST NOT contain dangling functions" in text
        assert "narrowly named collaborator object" in text
        assert "intentional public entry point or factory" in text

    def test__static_methods__are_exact_class_alternative_constructors(
        self,
        repository_root: Path,
    ) -> None:
        section: dict[str, object] = self._section(
            owner=self._policy(repository_root=repository_root),
            title="Use of static methods",
        )
        rules: list[str] = self._bullet_items(owner=section)
        example: dict[str, object] = next(
            block
            for block in self._blocks(owner=section)
            if block["type"] == "code"
        )

        assert rules == [
            (
                "A static method MUST be a non-polymorphic alternative "
                "constructor."
            ),
            (
                "A static method MUST return a complete, valid instance of its "
                "exact containing class."
            ),
            (
                "A static method MUST NOT bypass validation performed by the "
                "class's primary constructor."
            ),
            "A static method MUST NOT depend on instance state or class state.",
            (
                "A static alternative constructor MUST use a "
                "construction-oriented name such as `from_<source>`."
            ),
            (
                "An alternative constructor requiring subclass-aware "
                "construction MUST use a class method and MUST construct "
                "through `cls`."
            ),
            "An alternative constructor MUST NOT have an empty implementation.",
        ]
        assert example["language"] == "python"
        source: str = cast(str, example["source"])
        compile(source, "<policy-example>", "exec")
        assert "@staticmethod" in source
        assert "return Repository(" in source

    def test__documentation_and_typing__are_complete_and_human_readable(
        self,
        repository_root: Path,
    ) -> None:
        section: dict[str, object] = self._section(
            owner=self._policy(repository_root=repository_root),
            title="Documentation, typing, and encapsulation",
        )
        text: str = json.dumps(section)

        assert "NumPy-style docstring" in text
        assert "nearby inline comments" in text
        assert "consume an existing cohesive class" in text
        assert "encapsulate the existing class through composition" in text
        assert "private method" in text
        assert "receiving a method return value" in text
        assert "MUST NOT use Any, object" in text

    def test__constructors__cannot_have_empty_concrete_implementations(
        self,
        repository_root: Path,
    ) -> None:
        rules: str = " ".join(
            self._bullet_items(
                owner=self._section(
                    owner=self._policy(repository_root=repository_root),
                    title="Constructors",
                )
            )
        )

        assert "MUST initialize complete, valid instance state" in rules
        assert "MUST omit `__init__`" in rules
        assert "generated constructor MAY satisfy" in rules
        assert "abstract `__init__` MAY declare" in rules

    def test__prototype_persistence__uses_one_pre_durability_format(
        self,
        repository_root: Path,
    ) -> None:
        rules: str = " ".join(
            self._bullet_items(
                owner=self._section(
                    owner=self._policy(repository_root=repository_root),
                    title="General rules",
                )
            )
        )

        assert "one current canonical format" in rules
        assert "V1, V2, generation, schema-version" in rules
        assert "Git preserves superseded prototype history" in rules
        assert "strict closed-shape validation" in rules
        assert "Freeze the first numbered format" in rules
        assert "already external, released, or irreplaceable" in rules
        assert "versioning, compatibility, and migration policy" in rules

    def test__testing_policy__owns_mirrored_class_test_names(
        self, repository_root: Path
    ) -> None:
        """Verify test ownership, root resolution, and documentation rules.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Notes
        -----
        The policy source is inspected as the independent oracle. Passing
        establishes the presence of the required testing-policy language, not
        conformance of every historical test module.
        """

        testing_path: Path = (
            repository_root / "specs/json/policy/python/testing.json"
        )
        text: str = testing_path.read_text()

        assert "test__ClassName__method__slug_name.py" in text
        assert "method and slug_name are optional" in text
        assert "Every test module defines one test-owner class" in text
        assert "directory beneath tests mirrors the directory" in text
        assert "pytestconfig.rootpath" in text
        assert "complete NumPy-style docstring" in text
        assert "maintained executable usage artifacts" in text

    def test__package_initializers__do_not_own_implementations(
        self, repository_root: Path
    ) -> None:
        section: dict[str, object] = self._section(
            owner=self._policy(repository_root=repository_root),
            title="Package initializers",
        )
        text: str = json.dumps(section)

        assert "MUST be defined in a named implementation module" in text
        assert "MUST NOT be a dumping ground" in text

    def test__initializer_migrations__remain_separate(
        self, repository_root: Path
    ) -> None:
        policy: dict[str, object] = self._policy(
            repository_root=repository_root
        )
        extraction: str = json.dumps(
            self._section(owner=policy, title="Implementation extraction")
        )
        narrowing: str = json.dumps(
            self._section(owner=policy, title="Facade narrowing")
        )

        assert "re-exports" in extraction
        assert "deprecation" in narrowing
