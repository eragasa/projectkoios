<!-- Generated from specs/json/policy/mojo/testing.json. -->

# Project Koios Mojo testing policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/mojo/testing.json`](../../../specs/json/policy/mojo/testing.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/mojo/testing.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.mojo-test`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7c9a7c8cc196330df36a2ff705e75595f8ce012525597dad48a10d7a0865a572`

## Purpose

Define Project Koios requirements for proportionate Mojo tests, maintained evidence, ownership, independent oracles, fixtures, and honest acceptance claims. This policy mirrors the Python testing policy and adapts only language and framework mechanics.

## Scope

- New or materially changed Mojo tests in Project Koios owner repositories.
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
3. The Project Koios Mojo code policy.
4. This Project Koios Mojo testing policy.

## Code policy

| Field | Value |
| --- | --- |
| Policy ID | `projectkoios.code.mojo` |
| Policy version | `0.1.0` |
| Source | `specs/json/policy/mojo/code.json` |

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

- Mojo test functions are module-scope, accept no arguments, return `None`, and raise to indicate failure, matching `TestSuite` discovery requirements.
- Keep production targets in source modules and tests in owner-cohesive test modules except for minimal documentation examples.
- Each test file owns one cohesive struct, function family, package API, numerical kernel, or artifact contract.
- Every test file provides the maintained `main()` entry point that discovers and runs its tests when required by the selected toolchain.

## Naming

- Test files use `test_<owner>.mojo` and test functions begin with `test_` for `TestSuite` discovery.
- Test function names state the public surface, condition, and expected behavior in `snake_case`.
- Artifact-owned test files use concise repository vocabulary rather than generic or numeric names.
- Parameterized or generated cases include stable semantic labels in assertion messages and failure output.

## Test owner rules

- Each test establishes one named behavior with relevant assertions.
- Cases are independent and do not rely on execution order or mutable shared state.
- Use shallow grouping only when it improves ownership and readability.
- Test metadata does not turn a test owner into a production object, service container, or inheritance hierarchy.
- Focused, skipped, ignored, or expected-failure tests require an explicit temporary owner decision and MUST fail repository validation when accidentally committed outside that decision.
- Use standard-library assertion functions such as `assert_equal`, `assert_almost_equal`, `assert_true`, and `assert_raises` with informative messages.
- Approximate numerical tests state dtype, device, scale, independent expected value, absolute or relative tolerance, and nonfinite behavior.
- Run supported CPU and accelerator partitions explicitly; a CPU pass does not establish accelerator correctness or portability.

## Helper rules

- Test-only setup, assertion, and data builders are small module-owned functions or narrowly named support modules.
- Helpers own no independent evidence identity or pass claim.
- Helpers do not hide requirements, tolerances, transfer semantics, device placement, or expected errors and do not reproduce the production algorithm.
- Do not create a production Actionizer solely to construct test data.

## Fixture rules

- Prefer direct value-semantic inputs and small maintained fixtures.
- Use isolated temporary paths and explicit environment values for filesystem and process tests.
- State device, target, dtype, shape, layout, and ownership requirements for accelerator and tensor fixtures.
- Do not rely on test order, ambient current directories, developer-specific state, live network access, or mutable globals.
- Keep maintained binary and numerical fixtures compact and content-addressed where exact identity matters.

## Parameterization rules

- Use compile-time parameters or table-driven cases only when every case shares one requirement, oracle, acceptance rule, and failure interpretation.
- Give each meaningful dtype, shape, device, boundary, and algorithm partition a semantic identity in failure messages.
- Split cases when transfer behavior, error expectation, tolerance, or interpretation differs.
- Do not use broad generated loops that obscure which partition failed or replace named boundary examples.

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

- Cover malformed values, rejected shapes, unsupported dtypes or devices, boundary sizes, ownership transfers, raised errors, overflow behavior, and prohibited nonfinite values where applicable.
- Compile-time constraint tests establish only accepted or rejected type and parameter shapes; runtime tests remain required for runtime invariants.
- Foreign-pointer, device-memory, and unchecked-index boundaries require adversarial executable checks where possible without claiming tests prove safety.
- Do not use programmatic skips, command-line `--skip`, or reduced device coverage merely to obtain a pass without an explicit temporary owner decision.

## Stop conditions

- Stop when authority, evidence class, primary owner, public or mathematical requirement, independent oracle, acceptance rule, or separately required scientific protocol is missing or conflicting.
- Do not change expected values, weaken tolerances, add skips, remove tests, or alter production behavior merely to obtain a pass.
- Report whether the implementation, fixture, method, contract, reference, or environment is inconsistent instead of repairing evidence silently.

## Tooling and validation

| Concern | Maintained check |
| --- | --- |
| Compilation | The owner-maintained command using the pinned Mojo toolchain |
| Unit tests | `mojo run` over every maintained `TestSuite` test module |
| Formatting | The pinned Mojo formatter when selected by the owner repository |
| Target matrix | Owner-declared CPU, accelerator, dtype, and platform partitions |
| Generated artifacts | Byte-for-byte drift checks against authoritative sources |

- Run the cheapest affected tests first and broader owner-repository checks afterward.
- Type checking or compilation and test execution are separate evidence surfaces; neither substitutes for the other.
- A deterministic structural validator may establish naming, ownership, metadata, identifier, parameterization, typing, and resource-placement shape only.
- Generated Markdown is checked byte-for-byte against the deterministic rendering of its authoritative JSON source.

## Official guidance

| Source | Use |
| --- | --- |
| [Mojo testing](https://docs.modular.com/mojo/tools/testing) | Assertions, discovery, filtering, and TestSuite execution |
| [Mojo ownership](https://docs.modular.com/mojo/manual/values/ownership) | Transfer and borrowing behavior under test |
| [Mojo errors](https://docs.modular.com/mojo/manual/errors) | Raised-error expectations |
| [Mojo standard library testing](https://docs.modular.com/mojo/std/testing/) | Assertion APIs |

## Deferred

- Repository-specific TestSuite commands, pinned Mojo toolchain, and accelerator test matrix configuration and migration of unchanged legacy tests.
- Acceptance of claim-bearing evidence records and scientific protocols remains separately authorized.
- Cross-repository enforcement beyond each owner's maintained commands.
