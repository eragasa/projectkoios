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
  [exact replacement plan](https://github.com/eragasa/projectkoios-bootstrap/blob/a8db8406d16d29380f16151881edb2c7993d83e8/specs/json/tasks/pi-agent-console-mvp.json),
  task `migrate-task-family-to-bootstrap`; transfer is not complete and no
  retirement is authorized. The mothership owns the exact provider-surface and
  direct self-consumer manifest only; Bootstrap coordinates the aggregate from
  per-owner revision attestations. General serialization and document
  foundations and product and cross-repository architecture remain
  mothership-owned.
