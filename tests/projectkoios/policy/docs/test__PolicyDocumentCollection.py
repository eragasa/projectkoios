"""Contracts for recursive policy document collections."""

from __future__ import annotations

import pytest
from projectkoios.docs.base.document import BaseDocument
from projectkoios.policy.docs.collection import (
    PolicyCollection,
    PolicyCollectionMember,
    PolicyDocumentBinding,
    PolicyDocumentCollection,
)
from projectkoios.policy.docs.index import PolicyDocumentIndex
from projectkoios.serialization.lists import DataList
from projectkoios.serialization.typed_values import SerializableValue


class TestPolicyDocumentCollection:
    """Own recursive hierarchy, traversal, lookup, and uniqueness evidence."""

    def test__hierarchy__preserves_explicit_order_and_lookup(self) -> None:
        """Represent all policies through nested collections and leaf bindings.

        Notes
        -----
        Exact depth-first order and recursive identity lookup are the
        independent oracle. No directory or policy-ID ordering is inferred.
        """

        code: PolicyDocumentIndex = self._document(
            policy_id="projectkoios.code.python",
            title="Python code",
        )
        test: PolicyDocumentIndex = self._document(
            policy_id="projectkoios.code.python-test",
            title="Python testing",
        )
        python = PolicyCollection(
            collection_id="python",
            title="Python",
            members=DataList(
                items=(
                    PolicyDocumentBinding(
                        name="code",
                        source_path="specs/json/policy/python/code.json",
                        output_path="docs/policy/python/code.md",
                        document=code,
                    ),
                    PolicyDocumentBinding(
                        name="test",
                        source_path="specs/json/policy/python/testing.json",
                        output_path="docs/policy/python/testing.md",
                        document=test,
                    ),
                )
            ),
        )
        code_policies = PolicyCollection(
            collection_id="code_policies",
            title="Code policies",
            members=DataList(items=(python,)),
        )
        all_policies = self._collection_document(
            collection_id="all_policies",
            title="All policies",
            members=(code_policies,),
        )

        assert isinstance(all_policies, BaseDocument)
        assert all_policies.document_id == "all_policies"
        assert all_policies.sections
        assert "## Code policies" in all_policies.to_md()
        assert tuple(all_policies.iter_documents()) == (code, test)
        assert all_policies.require_collection(collection_id="python") is python
        assert all_policies.find(policy_id=test.policy_id) is test
        assert all_policies.require(policy_id=code.policy_id) is code

        reconstructed: PolicyDocumentCollection = (
            PolicyDocumentCollection.from_json(
                all_policies.to_json()
            )
        )
        assert reconstructed.to_dict() == all_policies.to_dict()
        assert reconstructed.sections == ()
        with pytest.raises(ValueError, match="unresolved"):
            reconstructed.to_md()

    def test__construction__rejects_cross_tree_duplicate_identity(self) -> None:
        """Reject duplicate policy IDs even when they occur in sibling branches.

        Notes
        -----
        Distinct local binding names and source paths isolate policy identity as
        the failure oracle.
        """

        document: PolicyDocumentIndex = self._document(
            policy_id="projectkoios.code.duplicate",
            title="Duplicate",
        )
        first = PolicyCollection(
            collection_id="first",
            title="First",
            members=DataList(
                items=(
                    PolicyDocumentBinding(
                        name="code",
                        source_path="specs/json/policy/first/code.json",
                        output_path="docs/policy/first/code.md",
                        document=document,
                    ),
                )
            ),
        )
        second = PolicyCollection(
            collection_id="second",
            title="Second",
            members=DataList(
                items=(
                    PolicyDocumentBinding(
                        name="test",
                        source_path="specs/json/policy/second/testing.json",
                        output_path="docs/policy/second/testing.md",
                        document=document,
                    ),
                )
            ),
        )

        with pytest.raises(ValueError, match="policy IDs"):
            self._collection_document(
                collection_id="all_policies",
                title="All policies",
                members=(first, second),
            )

    def test__construction__rejects_empty_or_mixed_collection(self) -> None:
        """Reject empty nodes and nodes mixing branches with leaves.

        Notes
        -----
        Homogeneous nonempty members keep hierarchy rendering deterministic and
        make each node either a branch or a leaf collection.
        """

        with pytest.raises(ValueError, match="nonempty"):
            PolicyCollection(
                collection_id="empty",
                title="Empty",
                members=DataList(items=()),
            )

        document: PolicyDocumentIndex = self._document(
            policy_id="projectkoios.mixed",
            title="Mixed",
        )
        leaf: PolicyDocumentBinding = PolicyDocumentBinding(
            name="code",
            source_path="specs/json/policy/mixed/code.json",
            output_path="docs/policy/mixed/code.md",
            document=document,
        )
        child = PolicyCollection(
            collection_id="child",
            title="Child",
            members=DataList(items=(leaf,)),
        )

        with pytest.raises(ValueError, match="must not mix"):
            PolicyCollection(
                collection_id="mixed",
                title="Mixed",
                members=DataList(items=(child, leaf)),
            )

    def _collection_document(
        self,
        *,
        collection_id: str,
        title: str,
        members: tuple[PolicyCollectionMember, ...],
    ) -> PolicyDocumentCollection:
        """Construct one resolved authoritative collection document.

        Parameters
        ----------
        collection_id
            Root collection identity.
        title
            Human-readable root title.
        members
            Resolved homogeneous root member inventory.

        Returns
        -------
        PolicyDocumentCollection
            Validated semantic collection document.
        """

        return PolicyDocumentCollection(
            schema_id=(
                "https://projectkoios.com/specs/json/policy/schema/v0/"
                "schema.json"
            ),
            schema_version=1,
            collection_id=collection_id,
            title=title,
            members=DataList(items=members),
        )

    def _document(self, *, policy_id: str, title: str) -> PolicyDocumentIndex:
        """Construct one minimal valid leaf Policy document.

        Parameters
        ----------
        policy_id
            Semantic leaf Policy identity.
        title
            Human-readable leaf title.

        Returns
        -------
        PolicyDocumentIndex
            Validated semantic leaf document.
        """
        values: dict[str, SerializableValue] = {
            "$schema": (
                "https://projectkoios.com/specs/json/policy/schema/v0/"
                "schema.json"
            ),
            "schema_version": 1,
            "policy_id": policy_id,
            "policy_version": "0.1.0",
            "status": "Draft",
            "title": title,
            "sections": [
                {
                    "title": "Rules",
                    "blocks": [
                        {"type": "bullet_list", "items": ["One rule."]}
                    ],
                    "sections": [],
                }
            ],
        }
        return PolicyDocumentIndex.from_dict(values)
