"""Contracts for semantic source-code blocks."""

from __future__ import annotations

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.code import CodeBlock


class TestCodeBlock:
    """Own semantic validation and deterministic rendering evidence."""

    def test__to_md__preserves_source(self) -> None:
        """Render source text without executing or rewriting it.

        Notes
        -----
        Exact Markdown and LaTeX strings are the independent rendering oracle.
        The retained ``source`` value establishes semantic immutability.
        """

        code: CodeBlock = CodeBlock(
            source='print("hello")',
            language="python",
        )

        assert isinstance(code, DataObjectModel)
        assert code.to_md() == '```python\nprint("hello")\n```\n'
        assert code.to_tex() == (
            '\\begin{verbatim}\nprint("hello")\n\\end{verbatim}\n'
        )
        assert code.source == 'print("hello")'

    def test__to_md__uses_collision_safe_fence(self) -> None:
        """Choose a fence longer than every source backtick run.

        Notes
        -----
        A four-backtick source requires a five-backtick fence. Exact output is
        the oracle that represented source remains unambiguous.
        """

        code: CodeBlock = CodeBlock(source="````", language=None)

        assert code.to_md() == "`````\n````\n`````\n"

    def test__construction__rejects_invalid_semantic_state(self) -> None:
        """Reject empty source and unsafe language-info strings.

        Notes
        -----
        Failure type and message establish the semantic construction boundary;
        no target-language parser participates.
        """

        with pytest.raises(ValueError, match="nonempty"):
            CodeBlock(source="")

        with pytest.raises(ValueError, match="syntax name"):
            CodeBlock(source="value", language="python unsafe")

    def test__to_tex__rejects_verbatim_terminator(self) -> None:
        """Reject source that cannot fit the fixed verbatim envelope.

        Notes
        -----
        The renderer does not escape or silently alter source. Explicit
        rejection is the oracle for the unsupported LaTeX boundary.
        """

        code: CodeBlock = CodeBlock(source=r"\end{verbatim}")

        with pytest.raises(ValueError, match="verbatim terminator"):
            code.to_tex()
