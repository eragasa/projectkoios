# Project Koios cross-repository contract catalog

This catalog provides one discovery point for contracts consumed across Project
Koios repository boundaries. It is intentionally not an inventory of every
owner-internal type, schema, processor configuration, or cache format.

Each linked contract remains authoritative in its owning repository. This
repository owns global contract-ID uniqueness and discovery only; it does not
copy component contract text or take over component semantics or acceptance
authority.

Contract identity, pre-release versioning, lifecycle, compatibility, and
conformance follow the
[`contract governance policy`](../policies/contracts.md). Task continuity and
handoff authority follow the
[`task continuity and handoff policy`](../policy/tasks/continuity-and-handoff.md).

| Contract ID | Owner | Current authoritative document | Architecture | Parent roadmap | Accepted baseline |
|---|---|---|---|---|---|
| `projectkoios.arch.python-test-declaration` | `projectkoios` | [`python-test-declaration.md`](python-test-declaration.md) | [Product architecture](../architecture/_system/product/index.md) | None | None |
| `projectkoios.references.candidate-manifest` | `projectkoios-references` | [`reference-evidence.md`](https://github.com/eragasa/projectkoios-references/blob/master/docs/contracts/reference-evidence.md#contract-metadata-candidate-manifest) | [Long-form authoring](../architecture/_system/product/index.md#evidence-grounded-long-form-authoring) | [`RAG-ROADMAP-01`](https://github.com/eragasa/projectkoios/issues/2) | None |
| `projectkoios.references.claim-locator` | `projectkoios-references` | [`reference-evidence.md`](https://github.com/eragasa/projectkoios-references/blob/master/docs/contracts/reference-evidence.md#contract-metadata-claim-locator) | [Long-form authoring](../architecture/_system/product/index.md#evidence-grounded-long-form-authoring) | [`RAG-ROADMAP-01`](https://github.com/eragasa/projectkoios/issues/2) | None |
| `projectkoios.search.evidence-unit` | `projectkoios-search` | [`retrieval-evidence.md`](https://github.com/eragasa/projectkoios-search/blob/master/docs/contracts/retrieval-evidence.md#contract-metadata-evidence-unit) | [Long-form authoring](../architecture/_system/product/index.md#evidence-grounded-long-form-authoring) | [`RAG-ROADMAP-01`](https://github.com/eragasa/projectkoios/issues/2) | None |
| `projectkoios.search.evidence-bundle` | `projectkoios-search` | [`retrieval-evidence.md`](https://github.com/eragasa/projectkoios-search/blob/master/docs/contracts/retrieval-evidence.md#contract-metadata-evidence-bundle) | [Long-form authoring](../architecture/_system/product/index.md#evidence-grounded-long-form-authoring) | [`RAG-ROADMAP-01`](https://github.com/eragasa/projectkoios/issues/2) | None |
| `projectkoios.workflow.core` | `projectkoios-workflow` | [`workflow-core.md`](https://github.com/eragasa/projectkoios-workflow/blob/master/docs/contracts/workflow-core.md#contract-metadata) | Pending focused current architecture | [`WORKFLOW-TRANSFER-01`](https://github.com/eragasa/projectkoios/issues/1) | None |

Default-branch links locate the current proposal. Only an exact commit link in
the `Accepted baseline` column identifies an accepted immutable specification.
No listed contract currently has an accepted baseline.

## Location convention

Component contracts use:

```text
<owning-repository>/docs/contracts/
```

Each owner directory contains a `README.md` index. One document may contain a
suite, but every independently versioned contract has its own metadata,
normative scope, and conformance subjects.

Cross-repository architecture remains in current system indexes under
`docs/architecture/`. Shared policies remain under `docs/policies/`, and product
use cases remain under `docs/use-cases/`. None is moved into the contract
catalog.

## Registration and change discipline

- The catalog reserves contract-ID uniqueness when a row is added.
- The owner repository controls contract content and proposes lifecycle
  transitions.
- Proposed contracts use target versions below `1.0.0`; Project Koios has no
  formal stable contract release.
- Change the authoritative document in its owner repository.
- Update this catalog only when identity, ownership, path, architecture,
  roadmap, or accepted baseline changes.
- Do not copy contract bodies into this repository.
- Do not infer acceptance from issue activity, implementation, tests, or use by
  a consumer.
- Preserve historical commit-pinned links when a contract moves.

## Legacy and owner-internal contracts

`projectkoios-ingestion/docs/contracts.md` remains a legacy aggregate of
implemented owner-internal ingestion contracts. It is not silently renumbered
or treated as an accepted release under this cross-repository governance
policy. Relevant boundaries enter this catalog through explicit IDs and
pre-release target versions.
