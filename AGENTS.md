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
  compatibility authorities during migration. The planned complete Task-family
  implementation owner is `projectkoios-bootstrap` under the
  [exact replacement plan](https://github.com/eragasa/projectkoios-bootstrap/blob/f8a0f126b20c9154fd57b500ac8309c9ede41d45/specs/json/tasks/pi-agent-console-mvp.json),
  task `migrate-task-family-to-bootstrap`; transfer is not complete and no
  retirement is authorized. General serialization and document foundations and
  product and cross-repository architecture remain mothership-owned.
