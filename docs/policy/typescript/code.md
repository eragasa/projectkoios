<!-- Generated from specs/json/policy/typescript/code.json. -->

# Project Koios TypeScript code policy

> **GENERATED MARKDOWN.**
> [`specs/json/policy/typescript/code.json`](../../../specs/json/policy/typescript/code.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Policy --source specs/json/policy/typescript/code.json --write`; do not edit it independently.

- Policy ID: `projectkoios.code.typescript`
- Policy version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `df6745ae5fe74440640a82a375cb6a91f90d78347b0bca62ffa016e4a9611f37`

## Purpose

Define the default TypeScript object model and implementation practices for Project Koios owner repositories. This policy mirrors the Python code policy where the language permits and adapts only the module, type-system, runtime, and tooling details specific to TypeScript.

## Scope

- New or materially changed TypeScript production code owned by Project Koios repositories.
- Architecture documents that classify TypeScript types and classes by role.
- Repository-local documentation, command-line, browser, service, and package tooling implemented in TypeScript.

## Exclusions

- Automatic repository-wide taxonomy renames or style rewrites of existing code.
- Scientific acceptance or correctness of domain algorithms.
- Replacement of owner-repository validation commands.
- A behavior-bearing universal object framework or required `BaseObject` runtime class.
- Unannounced removal of existing public package exports.

## Precedence

1. Accepted architecture and policy documents.
2. The owning repository's `AGENTS.md`, `package.json`, and `tsconfig.json`.
3. This Project Koios TypeScript code policy.
4. Pinned official TypeScript, Node.js, and typescript-eslint guidance referenced by this policy.

## Object model

The language-independent operation flow is `DataObjectActionRequest` to `DataObjectActionizer` to `DataObjectActionResult`. `BaseObject` is the architecture classification for struct-like represented state and function-like behavior; it is not a required runtime class or inheritance edge.

### Public boundaries

- `DataObject` is the nominal boundary for represented domain state or values.
- `DataObjectModel` is the immutable struct-like specialization used by requests and results.
- `DataObjectActionRequest` represents complete immutable intent for one domain operation.
- `DataObjectActionResult` represents the immutable outcome of one exact request.
- `DataObjectActionizer<Request, Result>` performs the operation through `action(request: Request): Result | Promise<Result>` and is not a `DataObject`.
- The containing package defines these boundaries without adding registries, ambient discovery, persistence, rendering, or transport behavior.

### DataObject

- Represent complete domain state with `readonly` properties and closed, explicit types.
- Validate intrinsic field invariants at the construction or parsing boundary.
- Expose only cheap, deterministic, unsurprising invariant methods and derived values.
- Do not own filesystem, network, process, clock, database, ambient discovery, mutable-global, rendering, or persistence effects.

### DataObjectActionRequest

- Represent complete immutable operation intent, including every input, parameter, applicable model identity, and operation identity.
- Derive request identity from represented intent rather than execution time, attempt number, or outcome.
- Do not contain live clients, open resources, stores, clocks, dependency containers, mutable progress, retry state, or transport response fields.

### DataObjectActionizer

- Perform one named operation expressed by an exact request type and return one exact result type.
- Own cross-object policy and operation-specific validation.
- Receive stores, clocks, clients, configuration, and authority explicitly.
- Retain an accurate semantic noun such as Composer, Processor, Reconciler, Executor, Validator, Detector, Coordinator, Assembler, Recognizer, Checker, or Ingester; `Actionizer` is an architecture role, not a mandatory suffix.
- Do not use service-location globals, reflective discovery, hidden mutable state, or a generic registry that erases domain ownership.

### DataObjectActionResult

- Bind the request, implementation or operation identity, configuration, model, output, and evidence identities that apply.
- Represent expected domain failure with a closed discriminated union rather than unbounded exception text.
- State limitations without implying human or scientific acceptance.
- Do not mutate the request or any input `DataObject`, and do not invent success values after an indeterminate or rejected operation.

## Package entry points

- Package and subpackage `index.ts` files normally define small intentional APIs or remain absent; they are not dumping grounds for every export below the package. An explicitly authorized source mirror may retain an authoritative sibling `index` module as a cohesive implementation module when changing that module boundary would defeat the mirror.
- Keep implementation classes, types, and functions in cohesive named modules even when an entry point re-exports them.
- List every intentional re-export explicitly. Do not use wildcard aggregation or reflective export discovery.
- A root package API is normally narrower than the combined APIs of its subpackages.
- Before removing an existing public export, inventory documented imports and known consumers and make an explicit compatibility or breaking-release decision.
- Use the `exports` field in `package.json` to define supported package entry points when publishing a package.

## TypeScript rules

### Base classes and abstract classes

- A `base.ts` module primarily defines classes intended for specialization.
- An abstract class that exists only as a specialization point is named `BaseClassName`.
- An abstract class with its own semantic role is named `ClassName`.
- A concrete class is named `ClassName`, including when it supports specialization.
- Use an interface, type alias, or composition instead of an abstract class when no shared runtime implementation or protected invariant exists.

### Source mirroring and file organization

- TypeScript does not impose a one-class-per-file convention. File boundaries follow domain cohesion, ownership, effects, and the authoritative architecture rather than class count.
- When TypeScript is an authorized source mirror of an implementation in another language, preserve the authoritative package, subpackage, and module boundaries where TypeScript permits. For example, `index.py` maps to `index.ts` and `validator.py` maps to `validator.ts` when those Python modules own the mirrored behavior.
- Do not fragment a source mirror into class-per-file modules merely because that layout is common in some TypeScript projects. Fragmentation requires an explicit architecture change that applies to the authoritative source and every maintained mirror.
- Keep private parsing, validation, and invariant collaborators in the mirrored owning module unless they have independent domain ownership or are genuinely shared across multiple modules.
- When code is not a source mirror, use the smallest cohesive named module that preserves clear ownership; neither one-class-per-file nor multi-class modules are universal defaults.

### Mathematical terminology in software names

Mathematically loaded vocabulary carries established technical meaning and must not be used as ornamental or generic software terminology. This principle is language-independent even though it is recorded here in the current authoritative TypeScript policy.

- Use terms such as projection, vector, tensor, kernel, manifold, orthogonal, scalar, or similar mathematical vocabulary only when the represented object, operation, or algorithm genuinely has that established mathematical meaning.
- The implementation contract, equations or algorithm, invariants, and mapped evidence must support the mathematical term; superficial resemblance, dimensional shape, or movement between software layers is insufficient.
- For ordinary data, UI, serialization, application, or transport changes, choose a precise domain term such as snapshot, view, view model, transport record, mapping, conversion, selection, or transformation according to the actual responsibility.
- Renaming a DTO, application shape, or transport record to `Projection` does not create a distinct semantic boundary and must not be used to avoid an ownership conflict, type-name collision, or required qualification.
- The same restriction applies to related class and operation names such as `Projector`: use them only for genuine mathematical projection, not as generic mapping or presentation behavior.

### Type safety

- Production projects MUST enable `strict`, `noUncheckedIndexedAccess`, and `exactOptionalPropertyTypes` unless a repository documents a bounded incompatibility.
- Use `unknown` for untrusted values and narrow or parse it before use; do not replace uncertainty with `any`.
- Do not use unchecked type assertions to bypass validation at JSON, environment, storage, network, or plugin boundaries.
- Use discriminated unions and exhaustive `never` checks for closed variants.
- Prefer inference for obvious local values and explicit annotations for exported APIs, recursive definitions, overloads, and boundaries where inference would hide intent.
- Use `readonly` arrays, tuples, and properties for represented immutable state; avoid exposing mutable containers through public APIs.
- Do not use numeric or heterogeneous enums for new domain vocabularies; prefer string-literal unions or `as const` objects when runtime values are required.

```typescript
type Outcome =
  | { readonly kind: "accepted"; readonly value: number }
  | { readonly kind: "rejected"; readonly reason: string };

function describeOutcome(outcome: Outcome): string {
  switch (outcome.kind) {
    case "accepted":
      return `accepted: ${outcome.value}`;
    case "rejected":
      return `rejected: ${outcome.reason}`;
    default: {
      const unreachable: never = outcome;
      return unreachable;
    }
  }
}
```

### Helper ownership

- In touched code, private helper behavior belongs to the `DataObject` or concrete Actionizer that owns the invariant or action.
- Do not accumulate module-level private helper functions or generic `Utils` and `Helpers` containers.
- Behavior genuinely shared by multiple owners belongs to a narrowly named collaborator with one real responsibility.
- A public module function is allowed only as an intentional entry point or factory, not as hidden implementation behavior.

### Use of static methods

- A static method MUST be a non-polymorphic alternative constructor.
- A static method MUST return a complete, valid instance of its exact containing class.
- A static method MUST NOT bypass validation performed by the primary constructor.
- A static method MUST NOT depend on instance state or mutable class state.
- A static alternative constructor MUST use a construction-oriented name such as `fromJson` or `fromRecord`.
- Subclass-aware construction MUST use an explicit factory parameter or a separate polymorphic factory; TypeScript static members MUST NOT assume Python-style `cls` semantics.
- An alternative constructor MUST NOT have an empty implementation.

```typescript
class Repository {
  readonly path: string;

  constructor(path: string) {
    if (path.length === 0) {
      throw new TypeError("path must be nonempty");
    }
    this.path = path;
  }

  static fromRecord(record: { readonly path: string }): Repository {
    return new Repository(record.path);
  }
}
```

### Constructors

- A concrete constructor MUST initialize complete, valid instance state.
- A concrete class with no initialization work MUST omit its constructor.
- An empty constructor body is prohibited.
- Parameter-property shorthand MAY initialize state when the resulting visibility, mutability, and validation remain explicit.
- An abstract class MAY declare a protected constructor boundary when it establishes a real shared invariant.
- Do not perform network, filesystem, process, database, or other externally observable effects in constructors.

### Modules, imports, and runtime compatibility

- Use one documented module system per published package; prefer standards-based ESM for new packages unless an owner requirement selects CommonJS.
- Use `import type` and `export type` when an import or export is erased and has no runtime role.
- Use runtime-correct file extensions and module resolution settings for the selected execution environment.
- Do not rely on path aliases that work only in the type checker unless the runtime, bundler, tests, and published declarations resolve them identically.
- Library packages publish JavaScript and declarations rather than raw TypeScript unless the consumer and runtime contract explicitly requires source publication.
- Generated declarations and build output are replaced deterministically and are not treated as authoritative source.

### Asynchronous code and errors

- Every created promise MUST be awaited, returned, deliberately aggregated, or explicitly marked as intentionally detached with documented error handling.
- Do not use an async executor function inside `new Promise`.
- Catch values are `unknown` and MUST be narrowed before reading fields.
- Expected domain outcomes use closed result values; exceptions represent programming errors, violated preconditions, cancellation, or unexpected operational failure.
- Preserve causal information when translating errors and do not expose secrets, tokens, or unbounded external payloads in messages.

### Prototype persistence

- Before an external, released, or irreplaceable durability boundary, maintain one current canonical representation and replace or regenerate it in place.
- Do not create `V1`, `V2`, generation, schema-version, or migration machinery merely to preserve prototype history; Git preserves superseded prototype history.
- Strict closed-shape validation, deterministic identities, and hashes still apply before durability.
- Freeze the first numbered format only at an explicit durability boundary with versioning, compatibility, and migration policy.

## Tooling profile

| Concern | Default |
| --- | --- |
| Type checking | `tsc --noEmit` with strict compiler options |
| Linting | ESLint flat configuration with typescript-eslint type-checked rules |
| Formatting | The owning repository's deterministic formatter |
| Testing | The owning repository's maintained TypeScript test command |
| Package inspection | A dry-run pack or equivalent exact published-file inspection |

- Use `typescript-eslint` typed linting with `parserOptions.projectService: true` or an owner-documented equivalent.
- Treat lint and type checking as separate maintained checks; a transpiler or test runner that erases types does not establish type correctness.
- Pin the runtime and package-manager major versions through repository-owned configuration and use lockfile-respecting clean installation in automated validation.
- Do not add a CI workflow where the owner repository has not authorized one.

## Official guidance

| Source | Use |
| --- | --- |
| [TypeScript TSConfig reference](https://www.typescriptlang.org/tsconfig/) | Strict compiler options and module configuration |
| [typescript-eslint typed linting](https://typescript-eslint.io/getting-started/typed-linting/) | Type-aware ESLint configuration |
| [Node.js package documentation](https://nodejs.org/api/packages.html) | Package entry points and module semantics |
| [Node.js TypeScript package guidance](https://nodejs.org/learn/typescript/publishing-a-ts-package) | Published JavaScript and declaration generation |

Official guidance informs this policy but does not override repository-owned architecture, policy, or maintained commands. Any future source pinning records an immutable revision and content identity without changing the policy version outside an authorized release branch.

## Validation

- Run the owning repository's clean install, type-check, lint, test, build, and package-inspection commands that apply to the changed surface.
- Validate generated artifacts byte-for-byte against their authoritative sources.
- Reject duplicate JSON members, unknown configuration fields where the tool supports closed validation, unresolved imports, type errors, lint errors, focused tests, unexpected skips, and stale generated output.
- A passing toolchain establishes software conformance only; it does not establish scientific correctness, release authority, publication authority, or human acceptance.

## Deferred

- Repository-specific formatter, package manager, bundler, test runner, browser environment, and runtime-version selection.
- Migration of unchanged legacy JavaScript or TypeScript code.
- Cross-repository enforcement beyond each owner's maintained commands.
