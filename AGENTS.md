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
  Current mothership Python and TypeScript task surfaces remain supported
  compatibility authorities until an explicit versioned cutover. Bootstrap is
  the temporary incubation owner under the
  [exact incubation plan](https://github.com/eragasa/projectkoios-bootstrap/blob/145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9/specs/json/tasks/pi-agent-console-mvp.json),
  task `migrate-task-family-to-bootstrap`; the standalone distribution is
  `projectkoios-tasks`, while consumers import `projectkoios.tasks`, never
  `projectkoios.bootstrap`. After stabilization and separate transfer
  authorization, the complete vertical slice returns to the mothership and the
  temporary distribution is retired without overlapping providers. An
  exhaustive consumer inventory is not required. General serialization,
  document foundations, product architecture, and final Task-family ownership
  remain mothership-owned.
