<!-- Generated from specs/json/tasks/pdf/creating-notes-from-transcript.json. -->

# Creating reading notes from a transcript

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/pdf/creating-notes-from-transcript.json`](../../../specs/json/tasks/pdf/creating-notes-from-transcript.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/pdf/creating-notes-from-transcript.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.creating-notes-from-transcript`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `de3572ec08db6f8f5c6f216b0ab7598bb2006dfafd832a06cc916e7883d3992e`

## Purpose

Describe the non-executable workflow for source-numbered, authored book notes, including a bounded Python composition action.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.creating-notes-from-transcript#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `reading-note-runbook` | docs/pdf/creating-notes-from-transcript.md | `c84ea46930f1c3d26a202cc4f5e2cd7138eee36a1760cdac9d1a1d2d63456f40` | 6232 |

## Tasks

### `create-reading-note-from-transcript` — Create a reading note from a transcript

Separate close reading, semantic composition, and vault projection without modifying the source transcript.

- Value: `traceable-book-reading`
- Estimated size: `small`
- Requirements bindings: `reading-note-runbook` (Whole runbook)

#### Inputs

- Edition identity, source-numbered book section, retained transcript, and lawful access to the PDF.

#### Outputs

- An authored section reading note linked from the book records.

#### Changes

- Describe the four handoffs from source selection through composition and rendering.

#### Acceptance

- The reading note uses citekey_notes.xx.yy.zz.md as applicable and distinguishes pages read from transcript coverage.

#### Non-goals

- Edit the PDF or transcript, generate unreviewed prose from OCR, or run a workflow engine.

### `select-reading-note-evidence` — Select the source section and evidence

Locate the printed section and account separately for transcript and direct PDF reading.

- Value: `bounded-reading-scope`
- Estimated size: `small`
- Requirements bindings: `reading-note-runbook` (Choose the section and verify the source)

#### Inputs

- Edition identity, source-numbered book section, retained transcript, and lawful access to the PDF.

#### Outputs

- A printed-page reading scope and an explicit source-ordered transcript span selection.

#### Changes

- Verify the source labels and mark pages read directly from the scan.

#### Acceptance

- No page read only in the PDF is presented as covered by the selected spans.

#### Non-goals

- Invent a section number, span ID, or coverage claim.

### `author-section-reading-draft` — Author the section draft

Explain the source in a separate SemanticDocument.

- Value: `source-grounded-exposition`
- Estimated size: `small`
- Requirements bindings: `reading-note-runbook` (Write the note)

#### Inputs

- A printed-page reading scope and an explicit source-ordered transcript span selection.

#### Outputs

- An authored SemanticDocument draft with source locators and an explicit evidence selection.

#### Changes

- State the question and prerequisites, preserve numbered examples and claims, and separate source content from reader inference.

#### Acceptance

- Source-dependent passages cite the reviewed edition and printed locators; proposed manuscript use is labeled.

#### Non-goals

- Treat the note as a transcript correction, original-source quotation, or checked proof by default.

### `compose-reading-note-document` — Compose and validate the semantic reading note

Bind the draft to an ordered subset of the supplied transcript.

- Value: `typed-reading-note`
- Estimated size: `small`
- Requirements bindings: `reading-note-runbook` (Compose a semantic note in Python)

#### Inputs

- An authored SemanticDocument draft with source locators and an explicit evidence selection.

#### Outputs

- A ReadingNoteResult with a semantic document, transcript identity, and source-numbered basename.

#### Changes

- Call ReadingNoteComposer with exact span IDs, chapter and section numbers, and separate reading and transcript scope labels.

#### Acceptance

- Absent or out-of-order spans fail; the authored sections and input transcript remain unchanged.

#### Non-goals

- Verify the actual author reading, render a view, or write vault files.

### `project-reading-note-to-vault` — Render and link the note in the book

Keep the reading note distinct from the source records and transcript artifacts.

- Value: `book-navigation`
- Estimated size: `small`
- Requirements bindings: `reading-note-runbook` (Name and link the note; Hempel pilot)

#### Inputs

- A ReadingNoteResult with a semantic document, transcript identity, and source-numbered basename.

#### Outputs

- An authored section reading note linked from the book records.

#### Changes

- Render with the existing Project Koios renderer; write only through the authorized caller and link from the chapter and section records.

#### Acceptance

- The canonical .00 remains the book TOC, names preserve the source numbering, and the PDF and transcript hashes are unchanged.

#### Non-goals

- Overwrite an existing authored note, publish the book source, or add an invented subsection.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `create-reading-note-from-transcript` | `select-reading-note-evidence` | Locate the printed section and account separately for transcript and direct PDF reading. |
| `create-reading-note-from-transcript` | `author-section-reading-draft` | Explain the source in a separate SemanticDocument. |
| `create-reading-note-from-transcript` | `compose-reading-note-document` | Bind the draft to an ordered subset of the supplied transcript. |
| `create-reading-note-from-transcript` | `project-reading-note-to-vault` | Keep the reading note distinct from the source records and transcript artifacts. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `select-reading-note-evidence` | A printed-page reading scope and an explicit source-ordered transcript span selection. | `author-section-reading-draft` | A printed-page reading scope and an explicit source-ordered transcript span selection. | Drafting needs an identified section and a verified reading scope. |
| `author-section-reading-draft` | An authored SemanticDocument draft with source locators and an explicit evidence selection. | `compose-reading-note-document` | An authored SemanticDocument draft with source locators and an explicit evidence selection. | The composer binds the reader’s draft, not the source prose. |
| `compose-reading-note-document` | A ReadingNoteResult with a semantic document, transcript identity, and source-numbered basename. | `project-reading-note-to-vault` | A ReadingNoteResult with a semantic document, transcript identity, and source-numbered basename. | Vault rendering requires a composed semantic document and stable basename. |
