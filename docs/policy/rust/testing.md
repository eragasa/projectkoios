<!-- Generated from specs/json/policy/rust/testing.json. -->

# Project Koios Rust testing policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/rust/testing.json`](../../../specs/json/policy/rust/testing.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/rust/testing.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.rust-test`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7c98eb8148c04d7529495406d6a8604d31c6513c9cdd15cf852ef65b633b19ac`

## Purpose

Define Project Koios requirements for proportionate Rust tests, maintained evidence, ownership, independent oracles, fixtures, and honest acceptance claims. This policy mirrors the Python testing policy and adapts only language and framework mechanics.

## Scope

- New or materially changed Rust tests in Project Koios owner repositories.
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
3. The Project Koios Rust code policy.
4. This Project Koios Rust testing policy.

## Code policy

| Field | Value |
| --- | --- |
| Policy ID | `projectkoios.code.rust` |
| Policy version | `0.1.0` |
| Source | `specs/json/policy/rust/code.json` |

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

- Use `#[cfg(test)] mod tests` for unit tests that legitimately exercise module-owned behavior.
- Use integration tests under `tests/` for public crate contracts and cross-module behavior.
- Use rustdoc tests for public examples and compile-fail constraints that belong in API documentation.
- Choose one primary owner and do not duplicate assertions across unit, integration, and documentation layers.

## Naming

- Unit test functions use descriptive `snake_case` names stating condition and behavior.
- Integration test files under `tests/` use concise artifact or public-surface names.
- Documentation tests demonstrate public API use and compile as maintained examples.
- Parameterized or generated cases carry stable semantic labels in failure output.

## Test owner rules

- Each test establishes one named behavior with relevant assertions.
- Cases are independent and do not rely on execution order or mutable shared state.
- Use shallow grouping only when it improves ownership and readability.
- Test metadata does not turn a test owner into a production object, service container, or inheritance hierarchy.
- Focused, skipped, ignored, or expected-failure tests require an explicit temporary owner decision and MUST fail repository validation when accidentally committed outside that decision.
- Tests may use `unwrap` or `expect` only when failure should immediately fail the test and the message or surrounding assertion preserves useful context.
- Feature-gated code is tested under the repository's supported default, minimal, and relevant combined feature sets without claiming every theoretical combination.
- Concurrency tests use deterministic coordination where possible and do not treat sleeps as the primary oracle.

## Helper rules

- Test-only builders and assertions remain private to the owning test module or a narrowly named shared test-support module.
- Helpers own no independent evidence identity or pass claim.
- Helpers do not hide requirements, tolerances, unsafe preconditions, or expected errors and do not reproduce the production algorithm.
- A shared test-support crate or module requires multiple real consumers and a bounded API.

## Fixture rules

- Prefer direct values, constructors, and small immutable fixtures.
- Use temporary directories and process-isolated resources for filesystem or process tests.
- Keep maintained binary, text, and structured fixtures compact and content-addressed where identity matters.
- Do not rely on test order, ambient current directories, developer-specific environment variables, network availability, or mutable global state.
- Use synchronization or serial execution only when the real contract requires shared state and document why isolation is impossible.

## Parameterization rules

- Use table-driven loops or a maintained parameterization framework only when every case shares one requirement and oracle.
- Property tests state generators, invariants, shrinking expectations, case budgets, and reproducible seeds for failures.
- Split cases when error variants, acceptance rules, or interpretations differ.
- Do not use fuzz or property-test volume as a substitute for named boundary examples and independent oracles.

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

- Cover invalid constructors, malformed parsing, unsupported versions, unknown fields, boundary sizes, integer overflow behavior, error variants, cancellation, and prohibited nonfinite values where applicable.
- Use compile-fail documentation tests or a maintained compile-test tool for rejected type and trait contracts; do not weaken production types to make negative cases compile.
- Unsafe boundaries require adversarial tests for aliasing, lengths, alignment, initialization, and foreign inputs where executable checks are possible.
- Do not use broad `#[ignore]`, unconditional retries, or `unwrap` in test setup when the resulting failure would hide relevant context.

## Stop conditions

- Stop when authority, evidence class, primary owner, public or mathematical requirement, independent oracle, acceptance rule, or separately required scientific protocol is missing or conflicting.
- Do not change expected values, weaken tolerances, add skips, remove tests, or alter production behavior merely to obtain a pass.
- Report whether the implementation, fixture, method, contract, reference, or environment is inconsistent instead of repairing evidence silently.

## Tooling and validation

| Concern | Maintained check |
| --- | --- |
| Compilation | `cargo check --all-targets` with supported features |
| Formatting | `cargo fmt --check` |
| Linting | `cargo clippy --all-targets -- -D warnings` with supported features |
| Tests | `cargo test` across supported targets and features |
| Documentation | rustdoc tests and owner-maintained documentation checks |

- Run the cheapest affected tests first and broader owner-repository checks afterward.
- Type checking or compilation and test execution are separate evidence surfaces; neither substitutes for the other.
- A deterministic structural validator may establish naming, ownership, metadata, identifier, parameterization, typing, and resource-placement shape only.
- Generated Markdown is checked byte-for-byte against the deterministic rendering of its authoritative JSON source.

## Official guidance

| Source | Use |
| --- | --- |
| [Rust Book: Writing Automated Tests](https://doc.rust-lang.org/book/ch11-00-testing.html) | Unit, integration, and test organization |
| [Cargo targets](https://doc.rust-lang.org/cargo/reference/cargo-targets.html) | Test and example target layout |
| [Rustdoc documentation tests](https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html) | Executable public examples and compile-fail tests |
| [Clippy](https://doc.rust-lang.org/clippy/) | Test-code linting and correctness diagnostics |

## Deferred

- Repository-specific Cargo test targets, feature matrix, and optional property-test framework configuration and migration of unchanged legacy tests.
- Acceptance of claim-bearing evidence records and scientific protocols remains separately authorized.
- Cross-repository enforcement beyond each owner's maintained commands.
