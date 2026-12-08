"""Contracts for semantic diagrams and the Mermaid implementation."""

from __future__ import annotations

from inspect import isabstract

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.diagrams import Diagram, MermaidDiagram


class TestDiagram:
    """Own the abstract diagram boundary and Mermaid rendering evidence."""

    def test__hierarchy__uses_concrete_mermaid_diagram(self) -> None:
        """Keep generic diagram meaning separate from Mermaid rendering.

        Notes
        -----
        Abstract-base inspection and nominal inheritance are the independent
        oracle for the intended ``MermaidDiagram <- Diagram`` relationship.
        """

        diagram: Diagram = MermaidDiagram(
            source="flowchart TD\n    A --> B"
        )

        assert isabstract(Diagram)
        assert isinstance(diagram, Diagram)
        assert isinstance(diagram, DataObjectModel)

    def test__rendering__preserves_mermaid_source(self) -> None:
        """Render Mermaid source through Markdown and LaTeX boundaries.

        Notes
        -----
        Exact outputs are the independent oracle. Markdown retains Mermaid
        notation while LaTeX retains source in a verbatim environment; passing
        does not execute or visually validate the represented diagram.
        """

        diagram: MermaidDiagram = MermaidDiagram(
            source="flowchart TD\n    A --> B"
        )

        assert diagram.to_md() == (
            "```mermaid\n"
            "flowchart TD\n"
            "    A --> B\n"
            "```\n"
        )
        assert diagram.to_tex() == (
            "\\begin{verbatim}\n"
            "flowchart TD\n"
            "    A --> B\n"
            "\\end{verbatim}\n"
        )

    def test__construction__rejects_empty_source(self) -> None:
        """Reject a Mermaid diagram without semantic source text.

        Notes
        -----
        The inherited construction failure establishes that concrete notation
        classes share the notation-independent diagram source invariant.
        """

        with pytest.raises(ValueError, match="nonempty"):
            MermaidDiagram(source="")
