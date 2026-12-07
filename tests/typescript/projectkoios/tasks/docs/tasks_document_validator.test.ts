import {
  mkdtemp,
  mkdir,
  readFile,
  symlink,
  writeFile,
} from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { TasksDocumentValidator } from "#projectkoios/tasks/docs/validator.js";

const repositoryRoot = path.resolve(".");
const schemaPath = "specs/json/tasks/schema/v0/schema.json";

describe("TasksDocumentValidator", () => {
  it("validates the shared exact source-evidence fixture", async () => {
    const sourcePath = "fixtures/tasks/source-evidence/valid.json";
    const validator = new TasksDocumentValidator({
      repositoryRoot,
      schemaPath,
      sourcePath,
    });

    const validated = await validator.validate();

    expect(validated.document.documentId).toBe(
      "projectkoios.tasks.source-evidence-fixture",
    );
    expect(
      Buffer.from(validated.sourceBytes).equals(await readFile(sourcePath)),
    ).toBe(true);
    const changed = validated.sourceBytes;
    changed[0] = 0;
    expect(validated.sourceBytes[0]).not.toBe(0);
  });

  it("rejects the shared duplicate-member fixture before schema validation", async () => {
    const validator = new TasksDocumentValidator({
      repositoryRoot,
      schemaPath,
      sourcePath: "fixtures/tasks/duplicate-member.json",
    });

    await expect(validator.validate()).rejects.toThrow("duplicate JSON member");
  });

  it("rejects byte_count above the shared safe-integer maximum", async () => {
    const root = await mkdtemp(path.join(tmpdir(), "projectkoios-tasks-"));
    const schemaTarget = path.join(root, schemaPath);
    const sourceTarget = path.join(root, "fixtures/tasks/source-evidence/valid.json");
    await mkdir(path.dirname(schemaTarget), { recursive: true });
    await mkdir(path.dirname(sourceTarget), { recursive: true });
    await writeFile(schemaTarget, await readFile(path.join(repositoryRoot, schemaPath)));
    const source = await readFile(
      path.join(repositoryRoot, "fixtures/tasks/source-evidence/valid.json"),
      "utf8",
    );
    await writeFile(
      sourceTarget,
      source.replace('"byte_count": 42', '"byte_count": 9007199254740992'),
    );
    const validator = new TasksDocumentValidator({
      repositoryRoot: root,
      schemaPath,
      sourcePath: "fixtures/tasks/source-evidence/valid.json",
    });

    await expect(validator.validate()).rejects.toThrow(
      "does not conform to the task schema",
    );
  });

  it("rejects source evidence whose byte count changed", async () => {
    const root = await mkdtemp(path.join(tmpdir(), "projectkoios-tasks-"));
    const schemaTarget = path.join(root, schemaPath);
    const sourceTarget = path.join(root, "fixtures/tasks/source-evidence/valid.json");
    const requirementTarget = path.join(
      root,
      "fixtures/tasks/source-evidence/requirements.txt",
    );
    await mkdir(path.dirname(schemaTarget), { recursive: true });
    await mkdir(path.dirname(sourceTarget), { recursive: true });
    await writeFile(schemaTarget, await readFile(path.join(repositoryRoot, schemaPath)));
    await writeFile(
      sourceTarget,
      await readFile(path.join(repositoryRoot, "fixtures/tasks/source-evidence/valid.json")),
    );
    await writeFile(requirementTarget, "Changed requirement.\n");
    const validator = new TasksDocumentValidator({
      repositoryRoot: root,
      schemaPath,
      sourcePath: "fixtures/tasks/source-evidence/valid.json",
    });

    await expect(validator.validate()).rejects.toThrow(
      "byte_count does not match source",
    );
  });

  it("rejects symbolic-link source evidence", async () => {
    const root = await mkdtemp(path.join(tmpdir(), "projectkoios-tasks-"));
    const schemaTarget = path.join(root, schemaPath);
    const sourceTarget = path.join(root, "fixtures/tasks/source-evidence/valid.json");
    const outsideTarget = path.join(tmpdir(), `projectkoios-outside-${path.basename(root)}.txt`);
    const linkedTarget = path.join(root, "requirements.txt");
    await mkdir(path.dirname(schemaTarget), { recursive: true });
    await mkdir(path.dirname(sourceTarget), { recursive: true });
    await writeFile(schemaTarget, await readFile(path.join(repositoryRoot, schemaPath)));
    const source = await readFile(
      path.join(repositoryRoot, "fixtures/tasks/source-evidence/valid.json"),
      "utf8",
    );
    await writeFile(
      sourceTarget,
      source.replace(
        "fixtures/tasks/source-evidence/requirements.txt",
        "requirements.txt",
      ),
    );
    await writeFile(
      outsideTarget,
      await readFile(
        path.join(repositoryRoot, "fixtures/tasks/source-evidence/requirements.txt"),
      ),
    );
    await symlink(outsideTarget, linkedTarget);
    const validator = new TasksDocumentValidator({
      repositoryRoot: root,
      schemaPath,
      sourcePath: "fixtures/tasks/source-evidence/valid.json",
    });

    await expect(validator.validate()).rejects.toThrow(
      "task source material must not be a symbolic link",
    );
  });

  it("rejects source evidence through an escaping parent link", async () => {
    const root = await mkdtemp(path.join(tmpdir(), "projectkoios-tasks-"));
    const checkoutRoot = path.join(root, "repository");
    const outsideRoot = path.join(root, "outside");
    const schemaTarget = path.join(checkoutRoot, schemaPath);
    const sourceTarget = path.join(
      checkoutRoot,
      "fixtures/tasks/source-evidence/valid.json",
    );
    await mkdir(path.dirname(schemaTarget), { recursive: true });
    await mkdir(path.dirname(sourceTarget), { recursive: true });
    await mkdir(outsideRoot);
    await writeFile(
      schemaTarget,
      await readFile(path.join(repositoryRoot, schemaPath)),
    );
    const source = await readFile(
      path.join(repositoryRoot, "fixtures/tasks/source-evidence/valid.json"),
      "utf8",
    );
    await writeFile(
      sourceTarget,
      source.replace(
        "fixtures/tasks/source-evidence/requirements.txt",
        "linked-source/requirements.txt",
      ),
    );
    await writeFile(
      path.join(outsideRoot, "requirements.txt"),
      await readFile(
        path.join(repositoryRoot, "fixtures/tasks/source-evidence/requirements.txt"),
      ),
    );
    await symlink(outsideRoot, path.join(checkoutRoot, "linked-source"), "dir");
    const validator = new TasksDocumentValidator({
      repositoryRoot: checkoutRoot,
      schemaPath,
      sourcePath: "fixtures/tasks/source-evidence/valid.json",
    });

    await expect(validator.validate()).rejects.toThrow(
      "task source material must remain inside the repository",
    );
  });

  it("rejects source evidence whose digest changed at equal length", async () => {
    const root = await mkdtemp(path.join(tmpdir(), "projectkoios-tasks-"));
    const schemaTarget = path.join(root, schemaPath);
    const sourceTarget = path.join(root, "fixtures/tasks/source-evidence/valid.json");
    const requirementTarget = path.join(
      root,
      "fixtures/tasks/source-evidence/requirements.txt",
    );
    await mkdir(path.dirname(schemaTarget), { recursive: true });
    await mkdir(path.dirname(sourceTarget), { recursive: true });
    await writeFile(schemaTarget, await readFile(path.join(repositoryRoot, schemaPath)));
    await writeFile(
      sourceTarget,
      await readFile(path.join(repositoryRoot, "fixtures/tasks/source-evidence/valid.json")),
    );
    const requirement = await readFile(
      path.join(repositoryRoot, "fixtures/tasks/source-evidence/requirements.txt"),
    );
    requirement[0] = requirement[0] === 65 ? 66 : 65;
    await writeFile(requirementTarget, requirement);
    const validator = new TasksDocumentValidator({
      repositoryRoot: root,
      schemaPath,
      sourcePath: "fixtures/tasks/source-evidence/valid.json",
    });

    await expect(validator.validate()).rejects.toThrow(
      "sha256 does not match source",
    );
  });
});
