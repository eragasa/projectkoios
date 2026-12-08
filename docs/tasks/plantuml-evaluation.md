<!-- Generated from specs/json/tasks/plantuml-evaluation.json. -->

# Deferred PlantUML evaluation

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/plantuml-evaluation.json`](../../specs/json/tasks/plantuml-evaluation.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/plantuml-evaluation.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.plantuml-evaluation`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f18457bc62477998e4f46e9ddc047fb8dc44ff582e89354b1084501056e41491`

## Purpose

Record deferred-priority work to evaluate PlantUML only if Mermaid layout and edge routing remain inadequate for reviewed architecture diagrams.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.plantuml-evaluation#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `diagram-architecture` | specs/json/architecture/projectkoios/docs/diagrams/index.json | `d251e4a9d8fab837a1131c5f235b1352b42b6cfafd385eb2be7eb00642bc7d62` | 1596 |

## Tasks

### `evaluate-plantuml-support` — Evaluate PlantUML support at deferred priority

Determine whether PlantUML provides enough class-diagram layout and edge-routing improvement to justify a second concrete Diagram implementation and rendering toolchain.

- Value: `diagram-legibility`
- Estimated size: `medium`
- Requirements bindings: `diagram-architecture` (Current diagram ownership and Mermaid implementation)

#### Inputs

- Current Diagram and MermaidDiagram architecture.
- Representative architecture diagrams whose edge routing is difficult to review.

#### Outputs

- Reviewed PlantUML adoption decision.

#### Changes

- Compare representative output and define the smallest acceptable adoption boundary.

#### Acceptance

- The decision explicitly retains Mermaid or authorizes a bounded PlantUML implementation.
- The decision accounts for deterministic rendering, local dependencies, generated artifacts, and Markdown reviewability.

#### Non-goals

- Implement PlantUML support before explicit reprioritization.
- Replace Mermaid solely because PlantUML has a larger feature inventory.
- Add workflow, execution, or CPN semantics to diagram records.

### `compare-diagram-layouts` — Compare Mermaid and PlantUML layout quality

Render the same representative class and architecture relationships with Mermaid and PlantUML and compare line crossings, edge routing, stability, and readability.

- Value: `layout-quality`
- Estimated size: `small`
- Requirements bindings: `diagram-architecture` (Current Mermaid architecture boundary)

#### Inputs

- Representative architecture diagrams whose edge routing is difficult to review.

#### Outputs

- Reviewed diagram-layout comparison.

#### Changes

- Create equivalent temporary Mermaid and PlantUML examples without changing production rendering.
- Record observed line crossings, routing controls, output stability, and renderer requirements.

#### Acceptance

- The comparison uses equivalent semantic relationships.
- The comparison identifies whether PlantUML materially improves the problematic layouts.

#### Non-goals

- Select a tool based only on feature lists or isolated trivial diagrams.
- Commit generated image artifacts as architecture authority.

### `define-plantuml-boundary` — Define a bounded PlantUML adoption boundary

Describe the minimum architecture, dependency, rendering, and validation changes that a future PlantUML implementation would require.

- Value: `operational-simplicity`
- Estimated size: `small`
- Requirements bindings: `diagram-architecture` (Current diagram class hierarchy and renderer relationship)

#### Inputs

- Current Diagram and MermaidDiagram architecture.

#### Outputs

- PlantUML adoption boundary proposal.

#### Changes

- Specify the prospective PlantUmlDiagram relationship to Diagram.
- Specify local deterministic rendering requirements and whether Markdown source or generated SVG is reviewed.
- Identify schema and renderer changes without implementing them.

#### Acceptance

- The proposal preserves authoritative JSON and one-way generated Markdown.
- The proposal does not require a network rendering service.
- The proposal keeps PlantUML optional until explicitly authorized.

#### Non-goals

- Add PlantUML, Java, Graphviz, containers, or external services now.
- Redesign task or CPN models.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `evaluate-plantuml-support` | `compare-diagram-layouts` | Provides representative evidence about layout quality and edge routing. |
| `evaluate-plantuml-support` | `define-plantuml-boundary` | Defines the smallest operationally acceptable adoption shape if the comparison supports PlantUML. |

## Dependencies

No prerequisite dependencies are asserted. Task and array order does not imply execution order.
