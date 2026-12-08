"""Class-owned contracts for semantic ``InlineCitation`` values.

These routine software-verification tests establish exact citation identity and
locator invariants. They do not resolve entries or select a citation style.
"""

from __future__ import annotations

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.inline_citation import InlineCitation


class TestInlineCitation:
    """Own immutable citation identity and validation evidence."""

    def test__construction__retains_unique_keys_and_optional_locator(
        self,
    ) -> None:
        """Retain ordered citation identities and one source locator.

        Exact tuple and string equality are the independent value oracle.
        Passing does not establish that cited entries exist in a bibliography.
        """

        citation: InlineCitation = InlineCitation(
            citation_keys=("first", "second"),
            locator="42",
        )

        assert isinstance(citation, DataObjectModel)
        assert citation.citation_keys == ("first", "second")
        assert citation.locator == "42"

    def test__construction__rejects_duplicate_citation_key(self) -> None:
        """Reject ambiguous repeated identities in one inline citation.

        A repeated exact key is the independent negative oracle. Passing does
        not assess semantic equivalence between differently spelled keys.
        """

        with pytest.raises(ValueError, match="duplicate citation key"):
            InlineCitation(citation_keys=("same", "same"))
