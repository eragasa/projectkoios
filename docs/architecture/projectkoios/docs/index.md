<!-- Generated from specs/json/architecture/projectkoios/docs/index.json. -->

# Subpackage projectkoios.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/index.json`](../../../../specs/json/architecture/projectkoios/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7da0f7a9252205826563a184a72ac75c2e29cdb1dd606fd1b4bbb03ced319058`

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

- `python/test/projectkoios/docs/test__BaseDocument.py` and `test__DocumentCollection.py` cover the complete-document boundary and identity collections.
- `python/test/projectkoios/docs/test__DocumentSection.py` covers recursion and every universal component in Markdown and LaTeX.
- `python/test/projectkoios/docs/test__Bibliography.py`, `test__InlineCitation.py`, and `test__Paragraph.py` cover citation semantics.
- `python/test/projectkoios/docs/equations/` covers equations and rendering models.
- `python/test/projectkoios/docs/test__BulletedList.py`, `test__NumberedList.py`, `test__Table.py`, `test__CodeBlock.py`, and `test__Diagram.py` cover universal block values.
- Configuration and validator tests cover repository routing and strict authoritative JSON validation.

## Source mapping

- `python/src/projectkoios/docs/base/document.py`
- `python/src/projectkoios/docs/section.py`
- `python/src/projectkoios/docs/collections.py`
- `python/src/projectkoios/docs/paragraph.py`
- `python/src/projectkoios/docs/equation.py`
- `python/src/projectkoios/docs/equation_rendering_model.py`
- `python/src/projectkoios/docs/inline_citation.py`
- `python/src/projectkoios/docs/citation_style.py`
- `python/src/projectkoios/docs/bibliography.py`
- `python/src/projectkoios/docs/bibliography_entry.py`
- `python/src/projectkoios/docs/lists/`
- `python/src/projectkoios/docs/structured_section.py`
- `python/src/projectkoios/docs/tables.py`
- `python/src/projectkoios/docs/code.py`
- `python/src/projectkoios/docs/diagrams.py`
- `python/src/projectkoios/docs/md/`
- `python/src/projectkoios/docs/latex/`
- `python/src/projectkoios/docs/configuration.py`
- `python/src/projectkoios/docs/validator.py`
