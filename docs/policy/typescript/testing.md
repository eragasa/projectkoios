<!-- Generated from specs/json/policy/typescript/testing.json. -->

# Project Koios TypeScript testing policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/typescript/testing.json`](../../../specs/json/policy/typescript/testing.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/typescript/testing.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.typescript-test`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `30e9a336f53888157e201ac3336b2eefb2689136d68fb41001e36cfa123b0070`

## Purpose

Define Project Koios requirements for proportionate TypeScript tests, maintained evidence, ownership, independent oracles, fixtures, and honest acceptance claims. This policy mirrors the Python testing policy and adapts only language and framework mechanics.

## Scope

- New or materially changed TypeScript tests in Project Koios owner repositories.
- Test-owned fixtures, schemas, golden bytes, structured evidence records, ownership records, and parameter cases.
- Software verification and separately authorized numerical verification, scientific validation, or uncertainty-quantification tests.

## Exclusions

- Automatic repository-wide rewrites of conforming existing tests.
- Scientific, numerical, uncertainty-quantification, publication, release, or human-acceptance claims inferred from routine software-verification evidence.
- Production behavior added solely to make test construction convenient.
- Weakening expectations, tolerances, or coverage merely to obtain a pass.

## Precedence

1. Accepted architecture, scientific specifications, and policy documents.
2. The owning repository's `AGENTS.md`, language configuration, and maintained commands.
3. The Project Koios TypeScript code policy.
4. This Project Koios TypeScript testing policy.

## Code policy

| Field | Value |
| --- | --- |
| Policy ID | `projectkoios.code.typescript` |
| Policy version | `0.1.0` |
| Source | `specs/json/policy/typescript/code.json` |

- Tests satisfy the same typing, ownership, helper, constructor, error, and package-boundary rules as production code unless this testing policy states a narrower test-specific adaptation.
- Test-only setup and assertion behavior may remain module-owned when a production abstraction would be artificial.
- Test code does not widen production APIs or weaken production invariants for convenience.

## Evidence classes

| Evidence class | Establishes | Does not establish |
| --- | --- | --- |
| Software verification | The implemented public software behavior matches its specified contract under tested conditions. | Numerical correctness, scientific adequacy, uncertainty quantification, release readiness, or human acceptance. |
| Numerical verification | A numerical implementation agrees with an independently derived mathematical oracle under an explicit criterion. | Physical-model adequacy, scientific validation, uncertainty quantification, or human acceptance. |
| Scientific validation | A declared use is adequate against trusted scientific or experimental reference evidence under a separately authorized protocol. | Adequacy outside the declared use or protocol, publication authority, or general human acceptance. |
| Uncertainty quantification | Declared uncertainty sources are characterized or propagated under an explicit uncertainty model or protocol. | Scientific adequacy outside that uncertainty model or automatic acceptance of a result. |

## Evidence profiles

### Routine

- Use for maintained software-verification tests whose claims remain bounded to ordinary software behavior.
- The evidence record owns identity, requirement, acceptance, claim boundary, limitations, and provenance without duplicating them across test names or comments.
- Method, oracle, interpretation, and limitations are included when they add material information.
- Routine evidence cannot be relabeled as numerical verification, scientific validation, uncertainty quantification, publication, release, or human acceptance.

### Claim-bearing

- Use for tests supporting an explicit numerical-verification, scientific-validation, uncertainty-quantification, or elevated software-contract claim.
- The evidence record owns identity, requirement, method, oracle, acceptance, interpretation, claim boundary, limitations, and provenance.
- External references require immutable content identity or explicit unresolved status.
- Deterministic structural validation supplements but does not replace semantic review of the oracle, acceptance criterion, interpretation, limitations, and provenance.

## Module ownership

- Choose exactly one primary owner: a public class or function, a package API, a component, a schema, a command, or another artifact contract.
- Co-locate tests with implementation or place them in a mirrored test tree according to one repository-owned convention; do not mix layouts opportunistically.
- Keep `describe` nesting shallow. A flat list is preferred when grouping does not clarify ownership.
- UI tests own observable user behavior rather than component instances or private state.

## Naming

- Name implementation-owned files `name.test.ts` or `name.test.tsx`; use `name.test-d.ts` for compile-time type contracts when the selected tool recognizes that form.
- Artifact-owned tests use concise repository vocabulary rather than generic `misc`, `utils`, or numeric names.
- Test names state the public surface, condition, and expected behavior without `should`, opaque identifiers, or implementation details.
- Parameterized cases use stable semantic labels rather than ordinal indexes or raw serialized values.

## Test owner rules

- Each test establishes one named behavior with relevant assertions.
- Cases are independent and do not rely on execution order or mutable shared state.
- Use shallow grouping only when it improves ownership and readability.
- Test metadata does not turn a test owner into a production object, service container, or inheritance hierarchy.
- Focused, skipped, ignored, or expected-failure tests require an explicit temporary owner decision and MUST fail repository validation when accidentally committed outside that decision.
- Vitest transforms TypeScript but does not type-check tests; run `tsc --noEmit` or an explicit type-test command separately.
- For UI tests, prefer accessible role and label queries and interactions that resemble user behavior; use test IDs only when semantic queries are not appropriate.
- Every promise created by a test is awaited, returned, or deliberately supervised so failures cannot escape the test lifecycle.

## Helper rules

- Test-only setup, assertion, and data builders are small module-owned helpers or narrowly named fixtures.
- Helpers own no independent evidence identity or pass claim.
- Helpers use visible semantic names, do not hide requirements or tolerances, and do not reproduce the production algorithm.
- Do not create a production Actionizer solely to construct test data.

## Fixture rules

- Prefer direct immutable values, factory functions, or maintained immutable resource records.
- Use framework fixtures only for genuine lifecycle management or materially shared setup.
- Reset or restore mocks, timers, globals, environment variables, DOM state, and module state between tests.
- Maintained inputs and compact fixtures live under the owning test surface; runtime scratch uses isolated temporary directories.
- Do not embed secrets, live credentials, or unbounded production data in fixtures.

## Parameterization rules

- Use data-driven cases only when all cases share the same requirement, oracle, acceptance rule, and failure interpretation.
- Use object-shaped cases when they are clearer than positional tuples.
- Split independently meaningful cases when their oracle, acceptance, or interpretation differs.
- Do not replace independently meaningful assertions with broad loops that obscure failing partitions.

## Oracle rules

- Use public contracts, fixed schemas, exact language semantics, independently derived mathematics, higher-precision or independently implemented methods, or approved trusted references.
- Do not use private behavior, production constants as the sole expectation, a reproduction of the production algorithm, or reviewer agreement as the primary oracle.
- Replace only external boundaries when isolation is required; do not mock the system under test.
- Golden bytes or text are valid only when exact representation is itself the contract and the golden source is independently maintained.

## Acceptance rules

- Use exact equality for exact state, canonical bytes, ordering, enums, identities, and exact mathematical zeros.
- Approximate acceptance states the represented quantity, units, dtype or precision, scale, independent expected result, criterion type, threshold and boundary, zero or subnormal handling, and nonfinite behavior where applicable.
- Keep test forward-error bounds distinct from production tolerances and scientific acceptance criteria.
- Round-trip success establishes only the round-trip representation contract.
- Do not update snapshots, golden files, expected values, or tolerances without independently establishing that the new result is correct.

## Layering rules

- Keep schema validation, runtime construction or parsing, canonical serialization, fixture orchestration, and generated-document drift checks distinct.
- Use integration tests only for genuine cross-surface contracts and public boundaries.
- A schema pass establishes wire shape, while runtime tests establish semantic and cross-field invariants.
- Evidence, contract, and regression intent remain orthogonal; regression and contract are not evidence classes.
- A passing software test cannot be promoted to numerical verification, scientific validation, uncertainty quantification, or human acceptance.

## Negative test rules

- Cover malformed syntax, wrong runtime types, unsupported versions, unknown fields, duplicate members, missing fields, boundary sizes, rejected promises, timeouts, and prohibited nonfinite values where applicable.
- Use `unknown` and real narrowing for malformed inputs; do not cast negative cases through `any` merely to satisfy the compiler.
- Type-level tests cover accepted and rejected assignments without weakening production declarations or suppressing unrelated diagnostics.
- Do not use broad snapshots, file-wide suppressions, `.only`, unexplained `.skip`, or retries merely to obtain a pass.

## Stop conditions

- Stop when authority, evidence class, primary owner, public or mathematical requirement, independent oracle, acceptance rule, or separately required scientific protocol is missing or conflicting.
- Do not change expected values, weaken tolerances, add skips, remove tests, or alter production behavior merely to obtain a pass.
- Report whether the implementation, fixture, method, contract, reference, or environment is inconsistent instead of repairing evidence silently.

## Tooling and validation

| Concern | Maintained check |
| --- | --- |
| Type checking | `tsc --noEmit` or the owner-maintained equivalent |
| Linting | Type-aware ESLint over production and test sources |
| Unit and integration tests | The owner-maintained Vitest, Node test runner, or framework command |
| Type contracts | The owner-maintained type-test command when public types are part of the contract |
| UI behavior | The selected Testing Library and real-browser checks where required |

- Run the cheapest affected tests first and broader owner-repository checks afterward.
- Type checking or compilation and test execution are separate evidence surfaces; neither substitutes for the other.
- A deterministic structural validator may establish naming, ownership, metadata, identifier, parameterization, typing, and resource-placement shape only.
- Generated Markdown is checked byte-for-byte against the deterministic rendering of its authoritative JSON source.

## Official guidance

| Source | Use |
| --- | --- |
| [Vitest writing tests](https://vitest.dev/guide/learn/writing-tests) | Test naming, organization, parameterization, and TypeScript execution |
| [Vitest mocking](https://vitest.dev/guide/mocking) | Mock reset and isolation behavior |
| [Testing Library guiding principles](https://testing-library.com/docs/guiding-principles/) | User-centered UI tests |
| [Testing Library queries](https://testing-library.com/docs/queries/about/) | Accessible query priority |

## Deferred

- Repository-specific test runner, browser environment, and Testing Library adapter configuration and migration of unchanged legacy tests.
- Acceptance of claim-bearing evidence records and scientific protocols remains separately authorized.
- Cross-repository enforcement beyond each owner's maintained commands.
