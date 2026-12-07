# Project Koios agent references

- Coding standards:
  [authoritative JSON](specs/json/policy/python/code.json),
  [generated Markdown](docs/policy/python/code.md)
- Testing standards:
  [authoritative JSON](specs/json/policy/python/testing.json),
  [generated Markdown](docs/policy/python/testing.md)
- Product architecture:
  [authoritative JSON](specs/json/architecture/_system/product/index.json),
  [generated Markdown](docs/architecture/_system/product/index.md)
- Python foundation architecture:
  [authoritative JSON](specs/json/architecture/projectkoios/index.json),
  [generated Markdown](docs/architecture/projectkoios/index.md),
  [documentation topology](docs/architecture/README.md)
- Tasks:
  [authoritative JSON](specs/json/tasks/),
  [generated Markdown](docs/tasks/).
  The mothership directly and permanently owns the complete `projectkoios.tasks`
  vertical slice: Task, DevelopmentTask, ArchitectureTask, ImplementationTask,
  graph records, schemas, validators, renderers, fixtures, conformance, and
  compatibility-preserving evolution. Implement it in the existing canonical
  source, test, specification, and fixture layout; do not create another
  distribution or a permanent Task subproject. Bootstrap consumes an exact
  mothership revision under the
  [integration plan](https://github.com/eragasa/projectkoios-bootstrap/blob/34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb/specs/json/tasks/pi-agent-console-mvp.json),
  task `integrate-mothership-task-family`, and owns only FastAPI task-management,
  Pi harness, and application-adapter behavior. The linked Bootstrap revision
  still names migration behavior and requires a separately authorized no-migration
  plan correction before integration. Current Python and TypeScript surfaces
  remain compatibility authorities through explicit versioning. The
  current plan preserves the existing schema, combined DevelopmentTask wire
  contract, and canonical serialization for unchanged mappings; no Task-family
  schema or document migration is planned. An exhaustive
  consumer inventory is not required.
