<!-- Generated from specs/json/policy/mojo/code.json. -->

# Project Koios Mojo code policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/mojo/code.json`](../../../specs/json/policy/mojo/code.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/mojo/code.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.mojo`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d3facfd039a4d2165c85cbc5e71ba651e69890810e7cb4a0f7870519ee356a7f`

## Purpose

Define the default Mojo object model and implementation practices for Project Koios owner repositories. This policy mirrors the Python code policy where Mojo permits and adapts ownership, traits, parameterization, error values, packages, and the evolving Mojo toolchain to Mojo semantics.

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
2. The owning repository's `AGENTS.md`, Mojo project configuration, and pinned toolchain.
3. This Project Koios Mojo code policy.
4. Pinned official Mojo language, standard-library, and tooling guidance referenced by this policy.

## Object model

The language-independent operation flow is `DataObjectActionRequest` to `DataObjectActionizer` to `DataObjectActionResult`. `BaseObject` is the architecture classification for struct-like represented state and function-like behavior; it is not a required runtime type or inheritance edge.

### Public boundaries

- `DataObject` is a role implemented by a value-semantic struct; no universal marker trait is required.
- `DataObjectModel` is the immutable struct-like specialization used by requests and results.
- `DataObjectActionRequest` represents complete operation intent.
- `DataObjectActionResult` represents the immutable outcome of one exact request.
- `DataObjectActionizer[Request, Result]` is a semantic trait or concrete operation struct whose `action` function accepts the exact request and returns the exact result or raises only as declared.
- The owning package adds no registry, ambient discovery, persistence, rendering, or transport behavior to these boundaries.

### DataObject

- Represent complete domain state with explicit fields and value semantics.
- Validate intrinsic field invariants at construction or parsing boundaries.
- Expose cheap, deterministic invariant methods and derived values without external effects.
- Do not own filesystem, network, process, clock, database, ambient discovery, mutable-global, rendering, or persistence effects.

### DataObjectActionRequest

- Represent complete operation intent, including every input, parameter, applicable model identity, and operation identity.
- Derive request identity from represented intent rather than execution time, attempt number, or outcome.
- Do not contain live clients, open resources, stores, clocks, dependency containers, mutable progress, retry state, or transport response fields.

### DataObjectActionizer

- Perform one named operation expressed by an exact request type and return one exact result type.
- Own cross-object policy and operation-specific validation.
- Receive stores, clocks, clients, configuration, and authority explicitly.
- Retain an accurate semantic noun such as Composer, Processor, Reconciler, Executor, Validator, Detector, Projector, Coordinator, Assembler, Recognizer, Checker, or Ingester; `Actionizer` is a role, not a mandatory suffix.
- Do not use ambient service location, reflective discovery, hidden mutable state, or a generic registry that erases domain ownership.

### DataObjectActionResult

- Bind the request, implementation or operation identity, configuration, model, output, and evidence identities that apply.
- Represent expected domain failure with a closed outcome vocabulary rather than only unstructured error text.
- State limitations without implying human or scientific acceptance.
- Do not mutate the request or inputs and do not invent success values after an indeterminate or rejected operation.

## Package entry points

- Package entry modules define small intentional APIs; they are not implementation modules or dumping grounds for every declaration below the package.
- Keep implementation structs, traits, aliases, and functions in cohesive named modules even when an entry point re-exports them.
- List intentional exports explicitly and avoid broad import or export aggregation.
- Keep package APIs narrower than the combined implementation surface.
- Before removing an existing public API, inventory consumers and make an explicit compatibility or breaking-release decision.

## Mojo rules

### Base traits and semantic traits

- A `base.mojo` module primarily defines traits or structs intended for specialization.
- A trait that exists only as a specialization point is named `BaseTypeName`.
- A trait with its own semantic role is named `TypeName`.
- A concrete struct is named `TypeName`, including when it supports parameterized reuse.
- Prefer small semantic traits and composition over broad inheritance-shaped abstractions.

### Ownership and value semantics

- Choose owned values, immutable references, mutable references, and explicit transfers according to the operation contract.
- Do not copy values merely to avoid understanding ownership; require `Copyable` only when copying is semantically correct and operationally acceptable.
- Use explicit transfer behavior when an operation consumes a value and do not use a value after transfer.
- Keep mutable aliases narrow and do not expose shared mutable state without a documented synchronization and invariant boundary.
- Declare origin and lifetime relationships explicitly where inference would hide a public borrowing contract.

### Helper ownership

- Private helper behavior belongs to the struct or concrete Actionizer that owns the invariant or action.
- Do not accumulate unrelated module-level helpers or generic utility containers.
- Behavior genuinely shared by multiple owners belongs to a narrowly named module, trait, or collaborator with one real responsibility.
- A public module function is an intentional entry point or factory, not hidden implementation behavior.

### Use of static methods

- A static method MUST be a non-polymorphic alternative constructor.
- A static method MUST return a complete, valid instance of its exact containing struct.
- A static method MUST NOT bypass validation performed by `__init__`.
- A static method MUST NOT depend on instance state or mutable global state.
- A static alternative constructor MUST use a construction-oriented name such as `from_json` or `from_record`.
- Subclass- or trait-aware construction MUST use an explicit factory abstraction rather than pretending a static method is polymorphic.
- An alternative constructor MUST NOT have an empty implementation.

### Constructors

- A concrete `__init__` MUST initialize complete, valid instance state.
- A concrete struct with no initialization work MUST use generated value semantics or omit a redundant custom initializer.
- An empty initializer body is prohibited.
- Construction MUST NOT perform hidden network, filesystem, process, database, or other externally observable effects.
- Fallible parsing or external loading belongs in an explicit raising factory or Actionizer, not a misleading pure initializer.

```mojo
struct Repository:
    var path: String

    fn __init__(out self, path: String) raises:
        if len(path) == 0:
            raise Error("path must be nonempty")
        self.path = path^
```

### Functions, errors, and parameterization

- Use `fn` for statically checked, performance-sensitive, or ownership-explicit boundaries and `def` only where its dynamic conveniences are intentionally required.
- A function that can raise MUST declare `raises`; expected domain outcomes SHOULD use closed result values when callers need machine-readable distinctions.
- Catch and translate errors only when adding stable domain context, preserving the original cause where the language and API permit.
- Use traits to state compile-time requirements for parameterized code and keep constraints as narrow as the implementation needs.
- Do not use metaprogramming or compile-time reflection to erase domain ownership or create implicit registries.

### Foreign and unsafe boundaries

- Treat pointer operations, foreign-function interfaces, device memory, and unchecked indexing as explicit safety boundaries.
- State ownership, lifetime, alignment, shape, initialization, aliasing, device, and synchronization requirements next to the boundary.
- Encapsulate unsafe or unchecked operations behind the smallest practical validated API.
- Test normal, boundary, and malformed inputs without claiming that tests prove memory safety or scientific correctness.

### Prototype persistence

- Before an external, released, or irreplaceable durability boundary, maintain one current canonical representation and replace or regenerate it in place.
- Do not create `V1`, `V2`, generation, schema-version, or migration machinery merely to preserve prototype history; Git preserves superseded prototype history.
- Strict closed-shape validation, deterministic identities, and hashes still apply before durability.
- Freeze the first numbered format only at an explicit durability boundary with versioning, compatibility, and migration policy.

## Tooling profile

| Concern | Default |
| --- | --- |
| Compilation | The pinned Mojo compiler and owner-maintained build command |
| Formatting | The pinned Mojo formatter when available and authorized by the owner repository |
| Testing | `TestSuite` discovery with owner-maintained `mojo run` commands |
| Documentation | The owner repository's maintained documentation checks |
| Toolchain | A repository-pinned Modular and Mojo version |

- Pin the Mojo toolchain because language and standard-library behavior continue to evolve.
- Do not assume source compatibility across toolchain updates; review diagnostics, ownership behavior, and generated artifacts explicitly.
- Keep CPU, accelerator, and platform support claims bounded to the tested owner configuration.
- Do not add a CI workflow where the owner repository has not authorized one.

## Official guidance

| Source | Use |
| --- | --- |
| [Mojo Manual](https://docs.modular.com/mojo/manual/) | Language semantics and syntax |
| [Mojo ownership](https://docs.modular.com/mojo/manual/values/ownership) | Ownership, borrowing, and transfer |
| [Mojo traits](https://docs.modular.com/mojo/manual/traits) | Polymorphism and generic constraints |
| [Mojo errors](https://docs.modular.com/mojo/manual/errors) | Raising and handling errors |
| [Mojo testing](https://docs.modular.com/mojo/tools/testing) | Assertions and TestSuite discovery |

Official guidance informs this policy but does not override repository-owned architecture, policy, or maintained commands.

## Validation

- Run the owning repository's compile, format, test, documentation, and package checks that apply to the changed surface using its pinned Mojo toolchain.
- Validate generated artifacts byte-for-byte against authoritative sources.
- Reject compiler errors, ownership errors, failing tests, unexpected skips, stale generated output, and toolchain drift.
- A passing Mojo toolchain establishes software conformance only; it does not establish numerical correctness, accelerator portability, scientific validation, release authority, publication authority, or human acceptance.

## Deferred

- Repository-specific Modular version, accelerator targets, packaging, formatter, benchmarking, and numerical-library selection.
- Migration of unchanged legacy Mojo code.
- Cross-repository enforcement beyond each owner's maintained commands.
