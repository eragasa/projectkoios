import { readFile } from "node:fs/promises";
import { describe, expect, it } from "vitest";
import {
  Repository,
  RepositoryWorktree,
} from "#projectkoios/repository/base.js";
import {
  RepositoryWorktreeSnapshot,
} from "#projectkoios/repository/worktree.js";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";

async function task(path: string): Promise<TasksDocumentIndex> {
  return TasksDocumentIndex.fromJson(await readFile(path));
}

describe("RepositoryWorktreeSnapshot", () => {
  it("retains exact worktree identity and allows empty tasks", () => {
    const worktree = new RepositoryWorktree({
      repository: new Repository({ name: "projectkoios" }),
      root: "projectkoios",
    });

    const snapshot = new RepositoryWorktreeSnapshot({
      worktree,
      tasks: [],
    });

    expect(snapshot.worktree).toBe(worktree);
    expect(snapshot.tasks).toEqual([]);
    expect(Object.isFrozen(snapshot.tasks)).toBe(true);
    expect(Object.isFrozen(snapshot)).toBe(true);
  });

  it("retains unique tasks in source order", async () => {
    const first = await task("specs/json/tasks/typescript-task-domain.json");
    const second = await task("specs/json/tasks/version-management.json");

    const snapshot = new RepositoryWorktreeSnapshot({
      worktree: new RepositoryWorktree({
        repository: new Repository({ name: "projectkoios" }),
        root: "projectkoios",
      }),
      tasks: [first, second],
    });

    expect(snapshot.tasks).toEqual([first, second]);
  });

  it("requires exact represented types", async () => {
    const source = await task("specs/json/tasks/typescript-task-domain.json");
    class SpecializedWorktree extends RepositoryWorktree {}

    expect(
      () => new RepositoryWorktreeSnapshot({
        worktree: new SpecializedWorktree({
          repository: new Repository({ name: "projectkoios" }),
          root: "projectkoios",
        }),
        tasks: [],
      }),
    ).toThrow("RepositoryWorktree");
    expect(
      () => new RepositoryWorktreeSnapshot({
        worktree: new RepositoryWorktree({
          repository: new Repository({ name: "projectkoios" }),
          root: "projectkoios",
        }),
        tasks: [source, {} as TasksDocumentIndex],
      }),
    ).toThrow("TasksDocumentIndex");
  });

  it("rejects duplicate task document IDs", async () => {
    const source = await task("specs/json/tasks/typescript-task-domain.json");

    expect(
      () => new RepositoryWorktreeSnapshot({
        worktree: new RepositoryWorktree({
          repository: new Repository({ name: "projectkoios" }),
          root: "projectkoios",
        }),
        tasks: [source, source],
      }),
    ).toThrow("document IDs must be unique");
  });

  it("declares the exact repository/worktree package subpath", async () => {
    const packageJson: unknown = JSON.parse(
      await readFile("package.json", "utf8"),
    );
    if (
      typeof packageJson !== "object"
      || packageJson === null
      || !("exports" in packageJson)
    ) {
      throw new Error("package exports must be present");
    }
    const exports: unknown = packageJson.exports;
    if (typeof exports !== "object" || exports === null) {
      throw new Error("package exports must be a mapping");
    }

    expect(Reflect.get(exports, "./repository/worktree")).toEqual({
      types: "./dist/typescript/projectkoios/repository/worktree.d.ts",
      import: "./dist/typescript/projectkoios/repository/worktree.js",
    });
  });
});
