import { readFile } from "node:fs/promises";
import { describe, expect, it } from "vitest";
import { Repository, RepositoryWorktree } from "#projectkoios/repository/base.js";
import {
  RepositoryTaskTranscriptComposer,
  RepositoryTaskTranscriptRequest,
} from "#projectkoios/repository/console/task_transcript.js";
import { DevelopmentTask } from "#projectkoios/tasks/docs/index.js";

function request(): RepositoryTaskTranscriptRequest {
  return new RepositoryTaskTranscriptRequest({
    worktree: new RepositoryWorktree({
      repository: new Repository({
        name: "projectkoios",
        remoteUrl: "https://github.com/eragasa/projectkoios",
      }),
      root: ".",
    }),
    sourcePath: "specs/json/tasks/semantic-documents.json",
  });
}

describe("RepositoryTaskTranscriptComposer", () => {
  it("composes deterministic canonical task records", async () => {
    const composer = new RepositoryTaskTranscriptComposer();

    const first = await composer.action(request());
    const second = await composer.action(request());

    expect(first.sourceSha256).toBe(
      "8c34014325bf82b6e5d4ce50afeb6f6bf24111ae8ec0e746bf4a7c636c89e311",
    );
    expect(second.sourceSha256).toBe(first.sourceSha256);
    expect(second.transcript.transcriptIdentity).toBe(
      first.transcript.transcriptIdentity,
    );
    expect(first.transcript.transcriptIdentity).toBe(
      "urn:projectkoios:repository-task-transcript:sha256:4fd9c7579bc5c22057cc438742c3920871d04097a496f18fa343e836dbd91410",
    );
    expect(first.transcript.complete).toBe(false);
    expect(first.transcript.sourceSpanIds).toEqual([
      "specs/json/tasks/semantic-documents.json#whole-file",
    ]);
    const tasks = first.transcript.sections[2]?.content ?? [];
    expect(tasks.every((value) => value instanceof DevelopmentTask)).toBe(true);
    expect(
      tasks.map((value) =>
        value instanceof DevelopmentTask ? value.taskId : "unexpected"),
    ).toEqual([
      "establish-semantic-document-algebra",
      "separate-task-record-authority",
      "generate-semantic-document-schema",
      "establish-semantic-document-renderers",
      "deprecate-legacy-document-surfaces",
    ]);
  });

  it("rejects sources outside the Tasks inventory", () => {
    expect(
      () => new RepositoryTaskTranscriptRequest({
        worktree: request().worktree,
        sourcePath: "specs/json/policy/python/code.json",
      }),
    ).toThrow("specs/json/tasks");
  });

  it("declares the exact console package subpath", async () => {
    const packageJson: unknown = JSON.parse(await readFile("package.json", "utf8"));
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

    expect(Reflect.get(exports, "./repository/console/task-transcript")).toEqual({
      types:
        "./dist/typescript/projectkoios/repository/console/task_transcript.d.ts",
      import:
        "./dist/typescript/projectkoios/repository/console/task_transcript.js",
    });
    expect(Reflect.get(exports, "./repository/console/projection")).toEqual({
      types: "./dist/typescript/projectkoios/repository/console/projection.d.ts",
      import: "./dist/typescript/projectkoios/repository/console/projection.js",
    });
    expect(Reflect.get(exports, "./repository/console/editor")).toEqual({
      types: "./dist/typescript/projectkoios/repository/console/editor.d.ts",
      import: "./dist/typescript/projectkoios/repository/console/editor.js",
    });
  });
});
