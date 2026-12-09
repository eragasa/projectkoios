import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { describe, expect, it } from "vitest";
import * as taskDocs from "#projectkoios/tasks/docs/index.js";
import * as taskValidator from "#projectkoios/tasks/docs/validator.js";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";

function mapping(value: unknown, label: string): Record<string, unknown> {
  if (!isMapping(value)) {
    throw new TypeError(`${label} must be a mapping`);
  }
  return value;
}

function isMapping(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function sha256(value: Uint8Array): string {
  return createHash("sha256").update(value).digest("hex");
}

describe("Task compatibility baseline", () => {
  it("preserves the pre-specialization canonical JSON fingerprint", async () => {
    const fixtureBytes = await readFile(
      "fixtures/tasks/valid-direct-dependency.json",
    );
    const document = TasksDocumentIndex.fromJson(fixtureBytes);
    const canonicalBytes = document.toJson();

    expect(fixtureBytes.byteLength).toBe(3213);
    expect(sha256(fixtureBytes)).toBe(
      "f32bcf3b0dfa6ef4b507a66c9c35f51bed280c156209035db8c30f95fa71c3ef",
    );
    expect(canonicalBytes.byteLength).toBe(3213);
    expect(sha256(canonicalBytes)).toBe(
      "9015c1abf17071c925d18063d3316a50cb7a86caa1eadcf5d86176213cccb2c9",
    );
  });

  it("keeps TypeScript a DevelopmentTask compatibility mirror", () => {
    expect(Object.keys(taskDocs).sort()).toEqual([
      "DevelopmentTask",
      "MAX_SAFE_BYTE_COUNT",
      "TASK_SCHEMA_ID",
      "TaskDecompositionEdge",
      "TaskDependencyEdge",
      "TaskSourceBinding",
      "TaskSourceMaterial",
      "TasksDocumentIndex",
    ]);
    expect(Object.keys(taskValidator).sort()).toEqual([
      "TasksDocumentValidator",
      "ValidatedTasksDocument",
    ]);
    expect("Task" in taskDocs).toBe(false);
    expect("ArchitectureTask" in taskDocs).toBe(false);
    expect("ImplementationTask" in taskDocs).toBe(false);
  });

  it("preserves the committed declaration fingerprints", async () => {
    const indexDeclarations = await readFile(
      "dist/typescript/projectkoios/tasks/docs/index.d.ts",
    );
    const validatorDeclarations = await readFile(
      "dist/typescript/projectkoios/tasks/docs/validator.d.ts",
    );

    expect(indexDeclarations.byteLength).toBe(5120);
    expect(sha256(indexDeclarations)).toBe(
      "1dec7bb0752ba3b1295aad0f1a92896300b5b4d39fd004fc776b43c7e9e6d8c4",
    );
    expect(validatorDeclarations.byteLength).toBe(1124);
    expect(sha256(validatorDeclarations)).toBe(
      "5a050bfcb5221480808bfe4825534981dea58f1666a9bc9166284a4cd629dc76",
    );
  });

  it("preserves the private package compatibility entry points", async () => {
    const packageValue: unknown = JSON.parse(
      await readFile("package.json", "utf8"),
    );
    const packageMapping = mapping(packageValue, "package metadata");
    const exportsMapping = mapping(packageMapping.exports, "package exports");

    expect(packageMapping.name).toBe("@projectkoios/tasks");
    expect(packageMapping.version).toBe("0.2.0");
    expect(exportsMapping["./semantic"]).toEqual({
      types: "./dist/typescript/projectkoios/docs/semantic/index.d.ts",
      import: "./dist/typescript/projectkoios/docs/semantic/index.js",
    });
    expect(exportsMapping["./docs"]).toEqual({
      types: "./dist/typescript/projectkoios/tasks/docs/index.d.ts",
      import: "./dist/typescript/projectkoios/tasks/docs/index.js",
    });
    expect(exportsMapping["./docs/validator"]).toEqual({
      types: "./dist/typescript/projectkoios/tasks/docs/validator.d.ts",
      import: "./dist/typescript/projectkoios/tasks/docs/validator.js",
    });
    expect(exportsMapping["./schema"]).toBe(
      "./specs/json/tasks/schema/v0/schema.json",
    );
    expect(exportsMapping["./fixtures/*"]).toBe("./fixtures/tasks/*");
  });
});
