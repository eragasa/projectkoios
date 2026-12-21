<!-- Generated from specs/json/tasks/pdf/create-transcript-from-pdf.json. -->

# Create a transcript from a PDF

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/pdf/create-transcript-from-pdf.json`](../../../specs/json/tasks/pdf/create-transcript-from-pdf.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/pdf/create-transcript-from-pdf.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.create-transcript-from-pdf`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5554ffec250140809465c63c3cd8b8b1c0eb2ee2dcc77675d66bb420389d7d2c`

## Purpose

Describe a non-executable, source-preserving PDF-to-transcript procedure for the Hempel pilot, with both the PDF and transcript retained in projectkoios-notes after authorized execution.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.create-transcript-from-pdf#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `pdf-transcript-runbook` | docs/pdf/create-transcript-from-pdf.md | `7b08aabae036f97adabdb5b03ee4b255981948b444ffc0747ef65b00d76f2140` | 11623 |

## Tasks

### `create-transcript-from-pdf` — Create a transcript from a PDF

Describe how to turn an accessible PDF into a source-bound, reviewable transcript that stays with the PDF in projectkoios-notes.

- Value: `traceable-reading`
- Estimated size: `medium`
- Requirements bindings: `pdf-transcript-runbook` (Whole runbook, including scope, procedure, optional prompt, and proposed vault destinations)

#### Inputs

- A lawfully accessible PDF of an identified edition.
- A declared page selection and authorized processing and retention boundaries.

#### Outputs

- A private vault package with the unchanged PDF, raw evidence, transcript artifacts, and provenance.

#### Changes

- Record the acquisition, extraction, candidate transcription, source review, semantic composition, and vault retention as separate tasks.

#### Acceptance

- Every handoff names its input and output; any future run preserves the raw layer and makes observed coverage and limitations explicit.
- The Hempel pilot is a bounded three-page selection, not a claim of a complete section or book.

#### Non-goals

- Execute any task in this draft.
- Add an extractor, model integration, renderer, or workflow engine.
- Publish the source, upload it to a model, or treat transcription as scientific interpretation.

### `identify-transcript-source` — Identify the PDF and the selection

Freeze the source bytes, permissions, and page map before extraction.

- Value: `verified-source-identity`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Inputs and pilot scope; procedure step 1)

#### Inputs

- A lawfully accessible PDF of an identified edition.
- A declared page selection and authorized processing and retention boundaries.

#### Outputs

- An identified PDF and a source-and-selection manifest.

#### Changes

- Record edition, source location, retrieval date, byte count, SHA-256, and actual access and retention conditions.
- Map viewer pages to original printed and reprint labels and account for missing or ambiguous pages.

#### Acceptance

- The selected pages are ordered and resolve against the exact hashed PDF.
- The Hempel pilot maps viewer pages 12–14 to original printed pp. 6–8; page 28 is outside this selection.

#### Non-goals

- Infer permission to transmit or publish from the ability to read a scan.

### `capture-pdf-extraction-evidence` — Capture native extraction and OCR evidence

Preserve the machine evidence needed to inspect every transcribed passage.

- Value: `replayable-source-evidence`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Procedure step 2)

#### Inputs

- An identified PDF and a source-and-selection manifest.

#### Outputs

- Immutable ordered native and OCR evidence with producer and page provenance.

#### Changes

- Use Ingestion native extraction first and render and OCR pages or regions without adequate native text.
- Retain machine outputs verbatim and record producer versions, relevant settings, warning records, and region or span identities.

#### Acceptance

- Every selected page has extraction evidence or a recorded failure. Missing native text is not treated as a blank page.
- Native and OCR outputs remain distinguishable and refer to the same PDF and selection.

#### Non-goals

- Replace or silently repair raw outputs.

### `draft-pdf-transcript-candidate` — Make the transcript candidate

Derive readable text from retained evidence without claiming review.

- Value: `readable-transcript-candidate`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Procedure step 3; Optional LLM prompt: transcribe one page from evidence)

#### Inputs

- Immutable ordered native and OCR evidence with producer and page provenance.

#### Outputs

- A transcript candidate and a source-located uncertainty and edit log.

#### Changes

- Use the pinned Ingestion clean-transcript projection where its input contract applies.
- For unresolved regions, transcribe manually or use the runbook prompt inside the permitted processing boundary; record prompt and model/version if used.

#### Acceptance

- The candidate preserves in-scope source order, headings, numbering, notes, and mathematical notation, or marks uncertain cases explicitly.
- The candidate and edit log are separate from raw extraction and identify the pages or spans used.

#### Non-goals

- Guess missing words, correct the argument, resolve citations, or use an unapproved external model.

### `review-pdf-transcript-candidate` — Compare the candidate with the PDF

Check source fidelity and characterize exactly what was reviewed.

- Value: `auditable-source-review`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Procedure step 4)

#### Inputs

- A transcript candidate and a source-located uncertainty and edit log.
- An identified PDF and a source-and-selection manifest.

#### Outputs

- A reviewed selection or explicit unresolved status, with page coverage and discrepancies.

#### Changes

- Compare the candidate and raw evidence with visible pages; inspect reading order, page labels, footnote links, and symbols.
- Preserve the candidate and report what was corrected, omitted, unresolved, or reviewed only by sampling.

#### Acceptance

- The recorded review scope agrees with actual checked pages. Each unresolved reading has a locator and no missing page was silently accepted.

#### Non-goals

- Describe the pilot as a full-section, full-book, or scientifically validated transcription.

### `compose-semantic-pdf-transcript` — Compose the semantic transcript when evidence supports it

Use the Project Koios semantic contract without inventing source-span evidence.

- Value: `typed-transcript-provenance`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Procedure step 5; linked SemanticTranscript contract)

#### Inputs

- A reviewed selection or explicit unresolved status, with page coverage and discrepancies.
- Immutable ordered native and OCR evidence with producer and page provenance.

#### Outputs

- A validated SemanticTranscript or a documented reason why semantic composition was not possible.

#### Changes

- Bind an exact source identity, separate transcript identity, ordered source references and matching span IDs.
- Check reconstruction, source correlation, scope, and limitations; set complete to false for the Hempel pilot when the whole PDF is the declared source.

#### Acceptance

- Each source reference resolves to retained evidence and the ordered IDs match the provenance. Missing span evidence prevents a success claim.

#### Non-goals

- Turn a typed transcript into an authored reading note, article, proof, or publication acceptance record.

### `retain-pdf-transcript-in-notes` — Retain the PDF and transcript in projectkoios-notes

Keep the source PDF and derived transcript together at their private vault destination.

- Value: `private-vault-retention`
- Estimated size: `small`
- Requirements bindings: `pdf-transcript-runbook` (Procedure step 6; Proposed Hempel vault destinations)

#### Inputs

- A validated SemanticTranscript or a documented reason why semantic composition was not possible.
- A reviewed selection or explicit unresolved status, with page coverage and discrepancies.
- An identified PDF and a source-and-selection manifest.
- Immutable ordered native and OCR evidence with producer and page provenance.
- A transcript candidate and a source-located uncertainty and edit log.

#### Outputs

- A private vault package with the unchanged PDF, raw evidence, transcript artifacts, and provenance.

#### Changes

- Retain the Hempel PDF at projectkoios-notes/.private/books/Hempel1966/Hempel1966.pdf and the excerpt under transcripts/Hempel1966.02/printed-pp-006-008, together with the exact script and schema bytes.
- Verify copied bytes and record transcript status; use Hempel1966.00.md for the table of contents and the source-numbered Hempel1966.02.md, Hempel1966.02.01.md, and Hempel1966.02.02.md as metadata-only records.
- Link separately authored citekey_notes.xx.yy.zz.md notes from the chapter and section records. Reading scope and transcript coverage are independent.

#### Acceptance

- Source and transcript artifacts remain private under the declared vault policy; no source content or private evidence is copied into Project Koios.
- The manifest identifies the retained contents and hash checks pass; differing existing bytes block an overwrite.

#### Non-goals

- Enable vault synchronization, replace retained artifacts, or publish the PDF or transcript.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `create-transcript-from-pdf` | `identify-transcript-source` | Freeze the source bytes, permissions, and page map before extraction. |
| `create-transcript-from-pdf` | `capture-pdf-extraction-evidence` | Preserve the machine evidence needed to inspect every transcribed passage. |
| `create-transcript-from-pdf` | `draft-pdf-transcript-candidate` | Derive readable text from retained evidence without claiming review. |
| `create-transcript-from-pdf` | `review-pdf-transcript-candidate` | Check source fidelity and characterize exactly what was reviewed. |
| `create-transcript-from-pdf` | `compose-semantic-pdf-transcript` | Use the Project Koios semantic contract without inventing source-span evidence. |
| `create-transcript-from-pdf` | `retain-pdf-transcript-in-notes` | Keep the source PDF and derived transcript together at their private vault destination. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `identify-transcript-source` | An identified PDF and a source-and-selection manifest. | `capture-pdf-extraction-evidence` | An identified PDF and a source-and-selection manifest. | Extraction needs the exact source and selected pages. |
| `capture-pdf-extraction-evidence` | Immutable ordered native and OCR evidence with producer and page provenance. | `draft-pdf-transcript-candidate` | Immutable ordered native and OCR evidence with producer and page provenance. | The candidate must be derived from retained machine evidence. |
| `draft-pdf-transcript-candidate` | A transcript candidate and a source-located uncertainty and edit log. | `review-pdf-transcript-candidate` | A transcript candidate and a source-located uncertainty and edit log. | Review compares a specific candidate against the scan. |
| `review-pdf-transcript-candidate` | A reviewed selection or explicit unresolved status, with page coverage and discrepancies. | `compose-semantic-pdf-transcript` | A reviewed selection or explicit unresolved status, with page coverage and discrepancies. | Composition must carry the actual review scope and unresolved limitations. |
| `compose-semantic-pdf-transcript` | A validated SemanticTranscript or a documented reason why semantic composition was not possible. | `retain-pdf-transcript-in-notes` | A validated SemanticTranscript or a documented reason why semantic composition was not possible. | Retention must distinguish a validated semantic transcript from an explicitly incomplete attempt. |
