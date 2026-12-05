<!-- Generated from specs/json/architecture/projectkoios/docs/index.json. -->

# Subpackage projectkoios.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/index.json`](../../../../specs/json/architecture/projectkoios/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `0f3976289b28c6ed501f89243f7d849925c865b62a5f64bba20503e96c22029a`

## Current responsibility

The subpackage owns universal semantic document components and shared infrastructure for the configured Architecture, Policy, and Tasks families. `BaseDocument[SectionT: DocumentSection]` is the specialization-only complete-document boundary; `DocumentSection` is the universal recursive component specialized by concrete families.

Universal section content includes paragraphs, display equations, bulleted and numbered lists, string-valued tables, source-code blocks, Mermaid diagrams, and nested sections. Components may be absent. Markdown and LaTeX specializations preserve represented order without inventing placeholder content.

The package also owns family identity and repository-relative routing, strict bounded JSON validation, exact authoritative-byte retention, and reusable code and diagram values. Family-specific schema invariants and generated-file provenance remain with the Architecture, Policy, and Tasks packages.

## Semantic hierarchy

```mermaid
flowchart TD
    BD[BaseDocument SectionT] --> DS[DocumentSection]
    DS --> P[Paragraph]
    DS --> E[Equation]
    DS --> DL[DocumentList]
    DL --> BL[BulletedList]
    DL --> NL[NumberedList]
    DS --> BL
    DS --> NL
    DS --> T[Table]
    DS --> C[CodeBlock]
    DS --> D[MermaidDiagram]
    DS --> DS
    DS --> MS[MarkdownSection]
    DS --> TS[TexSection]
    P --> IC[InlineCitation]
    IC --> B[Bibliography]
    E --> ER[EquationRenderingModel]
```

## Shared family flow

```mermaid
flowchart TD
    C[Document-family configuration JSON] --> FC[DocumentFamilyConfiguration]
    FC --> F[DocumentFamily]
    F --> SD[Source discovery]
    F --> RC[DocumentRenderingContext]
    AV[Architecture validator] --> JV[JsonDocumentValidator]
    PV[Policy validator] --> JV
    TV[Tasks validator] --> JV
    JV --> SB[Pinned schema and exact source bytes]
    AR[Architecture renderer] --> DOC[Universal document components]
    PR[Policy renderer] --> DOC
    TR[Tasks renderer] --> DOC
```

## Navigation

- [Document base](base/index.md)
- [Document sections](section/index.md)
- [Document collections](collections/index.md)
- [Paragraphs](paragraph/index.md)
- [Equations](equation/index.md)
- [Equation rendering models](equation_rendering_model/index.md)
- [Inline citations](inline_citation/index.md)
- [Citation styles](citation_style/index.md)
- [Bibliographies](bibliography/index.md)
- [Bibliography entries](bibliography_entry/index.md)
- [Document lists](lists/index.md)
- [Structured section JSON](structured_section/index.md)
- [Tables](tables/index.md)
- [Code blocks](code/index.md)
- [Diagrams](diagrams/index.md)
- [Markdown specializations](md/index.md)
- [LaTeX specializations](latex/index.md)
- [Document-family configuration](configuration/index.md)
- [Strict JSON validation](validator/index.md)
- [Parent package](../index.md)

## Evidence

- `tests/projectkoios/docs/test__BaseDocument.py` and `test__DocumentCollection.py` cover the complete-document boundary and identity collections.
- `tests/projectkoios/docs/test__DocumentSection.py` covers recursion and every universal component in Markdown and LaTeX.
- `tests/projectkoios/docs/test__Bibliography.py`, `test__InlineCitation.py`, and `test__Paragraph.py` cover citation semantics.
- `tests/projectkoios/docs/equations/` covers equations and rendering models.
- `tests/projectkoios/docs/test__BulletedList.py`, `test__NumberedList.py`, `test__Table.py`, `test__CodeBlock.py`, and `test__Diagram.py` cover universal block values.
- Configuration and validator tests cover repository routing and strict authoritative JSON validation.

## Source mapping

- `src/python/projectkoios/docs/base/document.py`
- `src/python/projectkoios/docs/section.py`
- `src/python/projectkoios/docs/collections.py`
- `src/python/projectkoios/docs/paragraph.py`
- `src/python/projectkoios/docs/equation.py`
- `src/python/projectkoios/docs/equation_rendering_model.py`
- `src/python/projectkoios/docs/inline_citation.py`
- `src/python/projectkoios/docs/citation_style.py`
- `src/python/projectkoios/docs/bibliography.py`
- `src/python/projectkoios/docs/bibliography_entry.py`
- `src/python/projectkoios/docs/lists/`
- `src/python/projectkoios/docs/structured_section.py`
- `src/python/projectkoios/docs/tables.py`
- `src/python/projectkoios/docs/code.py`
- `src/python/projectkoios/docs/diagrams.py`
- `src/python/projectkoios/docs/md/`
- `src/python/projectkoios/docs/latex/`
- `src/python/projectkoios/docs/configuration.py`
- `src/python/projectkoios/docs/validator.py`
