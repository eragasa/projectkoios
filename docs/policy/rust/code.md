<!-- Generated from specs/json/policy/rust/code.json. -->

# Project Koios Rust code policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/rust/code.json`](../../../specs/json/policy/rust/code.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/rust/code.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.rust`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `c3ebf4fbc8076fa4a1ddb07621840b532d61ed84f13d4f842169c4a298af6dbf`

## Purpose

Define the default Rust object model and implementation practices for Project Koios owner repositories. This policy mirrors the Python code policy where Rust permits and adapts ownership, traits, errors, unsafe code, crates, and Cargo tooling to Rust semantics.

## Scope

- New or materially changed production code in the named language within Project Koios owner repositories.
- Architecture documents that classify language types by role.
- Repository-local documentation, command-line, service, package, and scientific tooling implemented in the language.

## Exclusions

- Automatic repository-wide taxonomy renames or style rewrites of existing code.
- Scientific acceptance or correctness of domain algorithms.
- Replacement of owner-repository validation commands.
- A behavior-bearing universal object framework or required `BaseObject` runtime type.
- Unannounced removal of existing public package APIs.

## Precedence

1. Accepted architecture and policy documents.
2. The owning repository's `AGENTS.md`, `Cargo.toml`, and toolchain configuration.
3. This Project Koios Rust code policy.
4. Pinned official Rust, Cargo, rustfmt, Clippy, and Rust API guidance referenced by this policy.

## Object model

The language-independent operation flow is `DataObjectActionRequest` to `DataObjectActionizer` to `DataObjectActionResult`. `BaseObject` is the architecture classification for struct-like represented state and function-like behavior; it is not a required runtime type or inheritance edge.

### Public boundaries

- `DataObject` is a role implemented by an immutable struct, enum, or validated newtype; no universal marker trait is required.
- `DataObjectModel` is the immutable struct-like specialization used by requests and results.
- `DataObjectActionRequest` represents complete immutable intent for one operation.
- `DataObjectActionResult` represents the immutable outcome of one exact request.
- `DataObjectActionizer<Request, Result>` is a semantic trait or concrete operation type whose `action` method consumes or borrows the request according to the operation contract.
- The owning crate adds no registry, ambient discovery, persistence, rendering, or transport behavior to these boundaries.

### DataObject

- Represent complete domain state with private fields and explicit constructors when invariants exist.
- Use derives only when their semantics are correct for every represented field.
- Expose cheap, deterministic invariant methods and derived values without external effects.
- Do not own filesystem, network, process, clock, database, ambient discovery, mutable-global, rendering, or persistence effects.

### DataObjectActionRequest

- Represent complete operation intent, including every input, parameter, applicable model identity, and operation identity.
- Derive request identity from represented intent rather than execution time, attempt number, or outcome.
- Do not contain live clients, open resources, stores, clocks, dependency containers, mutable progress, retry state, or transport response fields.

### DataObjectActionizer

- Perform one named operation expressed by an exact request type and return one exact result type.
- Own cross-object policy and operation-specific validation.
- Receive stores, clocks, clients, configuration, and authority explicitly through construction or method parameters.
- Retain an accurate semantic noun such as Composer, Processor, Reconciler, Executor, Validator, Detector, Projector, Coordinator, Assembler, Recognizer, Checker, or Ingester; `Actionizer` is a role, not a required suffix.
- Do not use global service locators, reflective registries, hidden mutable state, or a generic operation registry that erases domain ownership.

### DataObjectActionResult

- Bind the request, implementation or operation identity, configuration, model, output, and evidence identities that apply.
- Represent expected domain failure with a closed enum or `Result` error type rather than unstructured strings.
- State limitations without implying human or scientific acceptance.
- Do not mutate the request or inputs and do not invent success values after an indeterminate or rejected operation.

## Crate entry points

- `lib.rs` and public modules define small intentional APIs; they are not dumping grounds for every item below the crate.
- Keep implementation types and functions in cohesive modules even when crate entry points re-export them.
- Use explicit `pub use` declarations for intentional facades; avoid glob re-exports in public APIs.
- Keep visibility as narrow as possible, using private or `pub(crate)` items unless downstream consumers require a stable public API.
- Before removing a public item, inventory documented and downstream use and make an explicit compatibility or breaking-release decision.
- Public items include useful rustdoc, documented errors, panics, safety requirements, and examples where applicable.

## Rust rules

### Base traits and semantic traits

- A `base.rs` module primarily defines traits or types intended for specialization.
- A trait that exists only as a specialization point is named `BaseTypeName` only when that role is meaningful and documented.
- A trait with its own semantic role is named `TypeName`.
- A concrete struct or enum is named `TypeName`, including when it supports generic reuse.
- Prefer composition, bounded generics, and small semantic traits over inheritance-shaped trait hierarchies.

### Ownership and borrowing

- Choose owned values, shared borrows, mutable borrows, smart pointers, or clones according to the actual lifetime and ownership contract.
- Do not clone merely to silence the borrow checker; document why duplication is semantically and operationally acceptable.
- Accept borrowed forms such as `&str` and slices when ownership is unnecessary, and return owned values when the result must outlive borrowed inputs.
- Do not expose interior mutability or shared mutable state without a documented synchronization and invariant boundary.
- Keep lock scopes narrow and never hold a blocking lock across `.await`.

### Helper ownership

- Private helper behavior belongs to the struct, enum, or concrete operation type that owns the invariant or action.
- Do not accumulate generic `utils` modules or free functions with unrelated ownership.
- Behavior genuinely shared by multiple owners belongs to a narrowly named module, trait, or collaborator with one real responsibility.
- A public free function is an intentional entry point or constructor-like operation, not hidden implementation behavior.

### Constructors and conversions

- A constructor MUST return complete, valid state.
- Use `new` for the primary constructor, `try_new` when validation can fail, and descriptive constructors such as `from_parts` for alternate representations.
- Implement `From` only for infallible, lossless, and unsurprising conversions; use `TryFrom` for validation or possible failure.
- Do not expose public struct fields when doing so permits invalid state.
- A type with no construction invariant may rely on a literal, derive, or default only when that default is semantically valid.
- Construction MUST NOT perform hidden network, filesystem, process, database, or other externally observable effects.

```rust
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Repository {
    path: String,
}

impl Repository {
    pub fn try_new(path: impl Into<String>) -> Result<Self, RepositoryError> {
        let path = path.into();
        if path.is_empty() {
            return Err(RepositoryError::EmptyPath);
        }
        Ok(Self { path })
    }
}
```

### Errors and panics

- Use `Result<T, E>` for expected failure and typed domain errors for stable machine-readable distinctions.
- Reserve `panic!`, `unwrap`, and `expect` in production for impossible states whose invariant is local and documented; do not use them for ordinary external failure.
- Preserve error sources when translating errors and do not expose secrets or unbounded external payloads in messages.
- Use exhaustive matching for closed domain enums and avoid wildcard arms when they would hide newly added variants.
- Document public error and panic behavior where callers must account for it.

### Unsafe code

- Safe Rust is the default. New `unsafe` code requires a bounded need that cannot be met by an appropriate maintained safe abstraction.
- Every unsafe block MUST have a nearby `SAFETY:` explanation stating the invariants that make the operation valid.
- Encapsulate unsafe implementation behind the smallest practical safe API and test both its normal and adversarial boundaries.
- Do not use unsafe code to bypass ownership, lifetime, aliasing, initialization, thread-safety, or foreign-interface requirements without establishing them explicitly.
- Repository validation SHOULD deny undocumented unsafe blocks where supported.

### Async and concurrency

- Spawned tasks MUST be awaited, joined, supervised, or explicitly documented as detached with owned error reporting and cancellation behavior.
- Do not block an async executor thread with blocking I/O or long CPU work; use an appropriate blocking or compute boundary.
- Cancellation, timeout, retry, and partial-effect behavior are explicit parts of an async operation contract.
- Use channels and synchronization primitives with bounded ownership and shutdown behavior; avoid global mutable state.

### Prototype persistence

- Before an external, released, or irreplaceable durability boundary, maintain one current canonical representation and replace or regenerate it in place.
- Do not create `V1`, `V2`, generation, schema-version, or migration machinery merely to preserve prototype history; Git preserves superseded prototype history.
- Strict closed-shape validation, deterministic identities, and hashes still apply before durability.
- Freeze the first numbered format only at an explicit durability boundary with versioning, compatibility, and migration policy.

## Tooling profile

| Concern | Default |
| --- | --- |
| Build and type checking | `cargo check --all-targets --all-features` or owner-equivalent bounded feature checks |
| Formatting | `cargo fmt --check` |
| Linting | `cargo clippy --all-targets --all-features -- -D warnings` |
| Testing | `cargo test --all-targets --all-features` plus required documentation tests |
| Documentation | `cargo doc --no-deps` with denied rustdoc warnings where maintained |

- Pin the Rust toolchain or minimum supported Rust version where reproducibility or downstream compatibility requires it.
- Commit `Cargo.lock` for applications and workspaces; libraries follow their publication and workspace policy.
- Use feature flags additively and test supported feature combinations without creating an unbounded matrix.
- Do not add a CI workflow where the owner repository has not authorized one.

## Official guidance

| Source | Use |
| --- | --- |
| [The Rust Programming Language](https://doc.rust-lang.org/book/) | Ownership, errors, traits, testing, and concurrency |
| [The Cargo Book](https://doc.rust-lang.org/cargo/) | Packages, targets, features, and builds |
| [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) | Public API naming and conventions |
| [Clippy](https://doc.rust-lang.org/clippy/) | Additional correctness and idiom linting |
| [The Rustonomicon](https://doc.rust-lang.org/nomicon/) | Unsafe Rust invariants |

Official guidance informs this policy but does not override repository-owned architecture, policy, or maintained commands.

## Validation

- Run the owning repository's format, check, lint, test, documentation, build, and package-inspection commands that apply to the changed surface.
- Validate generated artifacts byte-for-byte against their authoritative sources.
- Reject compiler errors, denied warnings, undocumented unsafe blocks, failing tests, stale generated output, and unexpected ignored tests.
- A passing Rust toolchain establishes software conformance only; it does not establish scientific correctness, release authority, publication authority, or human acceptance.

## Deferred

- Repository-specific edition, minimum supported Rust version, async runtime, serialization framework, numerical crate, and feature policy.
- Migration of unchanged legacy Rust code.
- Cross-repository enforcement beyond each owner's maintained commands.
