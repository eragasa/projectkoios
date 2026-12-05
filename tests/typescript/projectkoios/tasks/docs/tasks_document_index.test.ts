import { readFile } from "node:fs/promises";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";

function mapping(value: unknown, label: string): Record<string, unknown> {
  if (!isMapping(value)) throw new Error(`${label} must be a mapping`);
  return value;
}

function isMapping(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function array(value: unknown, label: string): unknown[] {
  if (!Array.isArray(value)) throw new Error(`${label} must be an array`);
  const items: unknown[] = value;
  return items;
}

async function fixture(name: string): Promise<Record<string, unknown>> {
  const payload = await readFile(path.resolve("fixtures/tasks", name), "utf8");
  const value: unknown = JSON.parse(payload);
  return mapping(value, "fixture");
}

describe("TasksDocumentIndex", () => {
  it("round-trips the shared rooted-decomposition fixture", async () => {
    const values = await fixture("valid-rooted-decomposition.json");

    const document = TasksDocumentIndex.fromMapping(values);

    expect(document.documentId).toBe("projectkoios.tasks.fixture");
    expect(document.toMapping()).toEqual(values);
    expect(document.dependencyEdges).toEqual([]);
    expect(Object.isFrozen(document)).toBe(true);
  });

  it("round-trips dictionary and canonical JSON boundaries", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    const document = TasksDocumentIndex.fromDict(values);

    const reconstructed = TasksDocumentIndex.fromJson(document.toJson());

    expect(document.toDict()).toEqual(values);
    expect(reconstructed.toDict()).toEqual(values);
    expect(new TextDecoder().decode(document.toJson()).endsWith("\n")).toBe(
      true,
    );
  });

  it("accepts the shared direct output-to-input dependency fixture", async () => {
    const values = await fixture("valid-direct-dependency.json");

    const document = TasksDocumentIndex.fromMapping(values);

    expect(document.dependencyEdges).toHaveLength(1);
    expect(document.toMapping()).toEqual(values);
  });

  it("rejects unknown mapping fields", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    values.documentId = "projectkoios.tasks.not-snake-case";

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "task document fields must be exact",
    );
  });

  it("rejects unresolved source bindings", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    const tasks = array(values.tasks, "tasks");
    const task = mapping(tasks[0], "task");
    const bindings = array(task.source_bindings, "source_bindings");
    const binding = mapping(bindings[0], "source binding");
    binding.source_id = "missing-source";

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "must resolve to source_materials",
    );
  });

  it("rejects opaque identifiers from the shared invalid fixture", async () => {
    const base = await fixture("valid-rooted-decomposition.json");
    const cases = await fixture("invalid-identifiers.json");
    const identifiers = array(cases.identifiers, "identifiers");

    for (const identifier of identifiers) {
      if (typeof identifier !== "string") throw new Error("identifier must be a string");
      const values = structuredClone(base);
      const tasks = array(values.tasks, "tasks");
      const edges = array(values.decomposition_edges, "decomposition_edges");
      const task = mapping(tasks[1], "task");
      const edge = mapping(edges[0], "decomposition edge");
      task.task_id = identifier;
      edge.child_task_id = identifier;

      expect(() => TasksDocumentIndex.fromMapping(values)).toThrow();
    }
  });

  it("rejects duplicate decomposition endpoint pairs", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    const edges = array(values.decomposition_edges, "decomposition_edges");
    const duplicate = structuredClone(mapping(edges[0], "decomposition edge"));
    duplicate.contribution = "Different prose for the same endpoints.";
    edges.push(duplicate);

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "decomposition endpoint pairs must be unique",
    );
  });

  it("rejects decomposition cycles", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    const edges = array(values.decomposition_edges, "decomposition_edges");
    edges.push({
      parent_task_id: "verify-contract",
      child_task_id: "deliver-feature",
      contribution: "Introduces a prohibited cycle.",
    });

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "decomposition graph must be acyclic",
    );
  });

  it("rejects unary decomposition", async () => {
    const values = await fixture("valid-rooted-decomposition.json");
    const tasks = array(values.tasks, "tasks");
    const edges = array(values.decomposition_edges, "decomposition_edges");
    tasks.splice(2);
    edges.splice(1);

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "at least two children",
    );
  });

  it("rejects dependencies without an exact prerequisite output", async () => {
    const values = await fixture("valid-direct-dependency.json");
    const edges = array(values.dependency_edges, "dependency_edges");
    const edge = mapping(edges[0], "dependency edge");
    edge.prerequisite_output = "An undeclared output.";

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "prerequisite_output must match task outputs",
    );
  });

  it("rejects duplicate dependency endpoint pairs", async () => {
    const values = await fixture("valid-direct-dependency.json");
    const edges = array(values.dependency_edges, "dependency_edges");
    const duplicate = structuredClone(mapping(edges[0], "dependency edge"));
    duplicate.rationale = "Different prose for the same endpoints.";
    edges.push(duplicate);

    expect(() => TasksDocumentIndex.fromMapping(values)).toThrow(
      "dependency endpoint pairs must be unique",
    );
  });
});
