<!-- Generated from specs/json/tasks/repository-console-editor.json. -->

# Edit repository Tasks with semantic transcript review

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/repository-console-editor.json`](../../specs/json/tasks/repository-console-editor.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/repository-console-editor.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.repository-console-editor`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7a4b9e3195142c168425633adf8b98801ce5ad140636b5aa46554320da443a58`

## Purpose

Provide a trusted-environment repository console that edits repository-owned Tasks JSON, validates unsaved candidates, presents a SemanticTranscript review without raw HTML injection, and keeps configured generated Markdown current without introducing authentication, federation, workflow, publication, release, or deployment authority.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.repository-console-editor#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `repository-console-architecture` | specs/json/architecture/projectkoios/repository/console/index.json | `58820af0f7472c87e6e2e618deb04bf8e348028351e321d9f49d21fd6970ef84` | 3108 |
| `semantic-document-plan` | specs/json/tasks/semantic-documents.json | `8c34014325bf82b6e5d4ce50afeb6f6bf24111ae8ec0e746bf4a7c636c89e311` | 14898 |
| `python-code-policy` | specs/json/policy/python/code.json | `e30698a44dac1593cff843e2fcd56657f23f9a815a8453a27f15293d1f792e84` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |

## Tasks

### `establish-repository-console-editor` — Establish the repository Tasks editor

Provide one bounded local editing and semantic-review surface for repository-owned Tasks JSON documents.

- Value: `validated-local-document-editing`
- Estimated size: `medium`
- Requirements bindings: `repository-console-architecture` (Repository-local projection and editor authority boundary), `semantic-document-plan` (Canonical SemanticTranscript and Task-record direction), `python-code-policy` (Contained explicit implementation ownership), `python-testing-policy` (Direct validation, mutation, conflict, and artifact evidence)

#### Inputs

- The accepted repository-console transcript projection, repository console architecture, and Python implementation and testing policies.

#### Outputs

- A trusted-environment editor that validates unsaved source, presents SemanticTranscript review, and explicitly saves authoritative JSON with generated Markdown.

#### Changes

- Separate pure Tasks-to-transcript projection from repository file validation.
- Add a repository editor with inventory, read, preview, conflict-aware save, and deterministic Markdown regeneration.
- Add a safe browser view and configurable local HTTP boundary.

#### Acceptance

- Unsaved valid source produces a SemanticTranscript without mutating repository authority.
- Invalid source and stale expected SHA-256 values fail without modifying the selected source.
- Successful save updates the selected Tasks JSON and its configured generated Markdown.
- The browser constructs review content through DOM text nodes and receives restrictive no-store, nosniff, same-origin responses.

#### Non-goals

- Add tokens, login, remote repository discovery, federation, or a database.
- Authorize Task acceptance, workflow execution, publication, release, or deployment.
- Edit non-Tasks document families in this initial slice.

### `implement-repository-task-editor` — Implement validated Tasks editing and coordinated save

Validate unsaved UTF-8 Tasks JSON against configured schema, canonical record invariants, graph relationships, and source-material evidence before preview or save.

- Value: `safe-authoritative-task-editing`
- Estimated size: `medium`
- Requirements bindings: `repository-console-architecture` (Contained editor and authority boundary), `python-code-policy` (Explicit file and action ownership), `python-testing-policy` (Independent conflict and mutation evidence)

#### Inputs

- Repository console architecture, existing Tasks validators and renderer, and the pure semantic transcript projection.

#### Outputs

- RepositoryTaskEditor list, read, preview, and save operations plus the SemanticTranscript wire mapping.
- Exact source identity, optimistic conflict detection, and generated-Markdown coordination.

#### Changes

- List contained authoritative Tasks JSON sources while excluding schema artifacts and symlinks.
- Validate in-memory candidate text without first writing it to the repository.
- Save through same-directory temporary replacement only when the opened source SHA-256 remains current, then regenerate Tasks Markdown.

#### Acceptance

- Preview preserves exact candidate bytes and whole-file provenance in the resulting SemanticTranscript.
- Source-material byte counts and SHA-256 values are checked before preview and save.
- Focused tests prove no-mutation preview, invalid candidate rejection, stale-save rejection, successful JSON save, and generated Markdown update.

#### Non-goals

- Create a generic document database or persistence framework.
- Replace the configured Tasks validator, renderer, schema, or canonical records.
- Resolve concurrent edits across multiple machines.

### `implement-repository-console-browser-view` — Implement safe browser transcript review

Provide a usable browser editor for selecting Tasks sources, modifying JSON, validating live previews, reviewing semantic structure, and explicitly saving coordinated artifacts.

- Value: `rendered-review-without-terminal-json-editing`
- Estimated size: `medium`
- Requirements bindings: `repository-console-architecture` (Trusted browser and safe rendering boundary), `semantic-document-plan` (Presentation-neutral semantic review source), `python-testing-policy` (Browser boundary, wheel, and regression evidence)

#### Inputs

- RepositoryTaskEditor list, read, preview, and save operations plus the SemanticTranscript wire mapping.

#### Outputs

- A TypeScript browser client, DOM review view, standard-library trusted HTTP boundary, package exports, and command-line entry point.

#### Changes

- Render transcript sections and canonical records with DOM element construction and textContent.
- Debounce unsaved validation while retaining the authoritative SHA-256 used for save conflict detection.
- Serve contained routes with no-store, nosniff, restrictive same-origin Content Security Policy headers, and operator-configurable host and port.

#### Acceptance

- The browser can select configured Tasks sources and display a readable SemanticTranscript review.
- Hostile owner strings are never inserted as raw HTML.
- HTTP and browser-client tests cover inventory, read, preview, save, failure, headers, and exact package exports.
- An installed Python 3.14 wheel can launch the console against an explicit repository checkout.

#### Non-goals

- Add authentication, tokens, public exposure, remote fetching, or deployment configuration.
- Provide a general Markdown or HTML renderer authority in projectkoios.
- Replace specialized document editors for other families.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-repository-console-editor` | `implement-repository-task-editor` | Provides validated unsaved projection, exact source identity, conflict detection, and coordinated authoritative save. |
| `establish-repository-console-editor` | `implement-repository-console-browser-view` | Provides the usable safe browser editing and rendered-review surface over the editor contract. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `implement-repository-task-editor` | RepositoryTaskEditor list, read, preview, and save operations plus the SemanticTranscript wire mapping. | `implement-repository-console-browser-view` | RepositoryTaskEditor list, read, preview, and save operations plus the SemanticTranscript wire mapping. | The browser boundary must remain a client of the validated repository editor rather than acquire source or Task authority. |
