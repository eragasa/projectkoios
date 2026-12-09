import { readFile } from "node:fs/promises";
import { describe, expect, it } from "vitest";
import {
  Repository,
  RepositoryWorktree,
} from "#projectkoios/repository/base.js";

describe("Repository", () => {
  it("defines identity without a worktree", () => {
    const repository = new Repository({
      name: "projectkoios",
      remoteUrl: "https://github.com/eragasa/projectkoios",
    });

    expect(repository.name).toBe("projectkoios");
    expect(repository.remoteUrl).toBe(
      "https://github.com/eragasa/projectkoios",
    );
    expect("root" in repository).toBe(false);
    expect(Object.isFrozen(repository)).toBe(true);
  });
});

describe("repository package export", () => {
  it("declares the exact repository/base public subpath", async () => {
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

    expect(Reflect.get(exports, "./repository/base")).toEqual({
      types: "./dist/typescript/projectkoios/repository/base.d.ts",
      import: "./dist/typescript/projectkoios/repository/base.js",
    });
  });
});

describe("RepositoryWorktree", () => {
  it("composes one repository with an exact local root", () => {
    const repository = new Repository({ name: "projectkoios" });
    const worktree = new RepositoryWorktree({
      repository,
      root: "worktrees/projectkoios/topic",
    });

    expect(worktree).not.toBeInstanceOf(Repository);
    expect(worktree.repository).toBe(repository);
    expect(worktree.root).toBe("worktrees/projectkoios/topic");
    expect(Object.isFrozen(worktree)).toBe(true);
  });

  it("allows multiple roots to share one repository identity", () => {
    const repository = new Repository({ name: "projectkoios" });
    const main = new RepositoryWorktree({ repository, root: "projectkoios" });
    const topic = new RepositoryWorktree({
      repository,
      root: "worktrees/projectkoios/topic",
    });

    expect(main.repository).toBe(repository);
    expect(topic.repository).toBe(repository);
    expect(main.root).not.toBe(topic.root);
  });
});
