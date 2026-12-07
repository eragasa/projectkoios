import { readFile } from "node:fs/promises";
import path from "node:path";
import { describe, expect, it } from "vitest";
import {
  DevelopmentTask,
  MAX_SAFE_BYTE_COUNT,
  TaskDecompositionEdge,
  TaskDependencyEdge,
  TaskSourceBinding,
  TaskSourceMaterial,
} from "#projectkoios/tasks/docs/index.js";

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

describe("task semantic records", () => {
  it("round-trips exact snake_case mappings from the shared fixture", async () => {
    const document = await fixture("valid-direct-dependency.json");
    const sourceMappings = array(document.source_materials, "source_materials");
    const taskMappings = array(document.tasks, "tasks");
    const decompositionMappings = array(
      document.decomposition_edges,
      "decomposition_edges",
    );
    const dependencyMappings = array(document.dependency_edges, "dependency_edges");
    const taskMapping = mapping(taskMappings[0], "task");
    const bindingMappings = array(taskMapping.source_bindings, "source_bindings");

    const source = TaskSourceMaterial.fromMapping(sourceMappings[0]);
    const binding = TaskSourceBinding.fromMapping(bindingMappings[0]);
    const task = DevelopmentTask.fromMapping(taskMapping);
    const decomposition = TaskDecompositionEdge.fromMapping(decompositionMappings[0]);
    const dependency = TaskDependencyEdge.fromMapping(dependencyMappings[0]);

    expect(source.toMapping()).toEqual(sourceMappings[0]);
    expect(binding.toMapping()).toEqual(bindingMappings[0]);
    expect(task.toMapping()).toEqual(taskMapping);
    expect(decomposition.toMapping()).toEqual(decompositionMappings[0]);
    expect(dependency.toMapping()).toEqual(dependencyMappings[0]);
    expect(Object.isFrozen(task)).toBe(true);
    expect(Object.isFrozen(task.inputs)).toBe(true);
  });

  it("rejects byte counts above the shared safe-integer maximum", () => {
    expect(
      () => new TaskSourceMaterial({
        sourceId: "requirements",
        role: "requirements_source",
        repositoryPath: "requirements.txt",
        sha256: "0".repeat(64),
        byteCount: MAX_SAFE_BYTE_COUNT + 1,
      }),
    ).toThrow("safe integer");
  });

  it("rejects duplicate structural source bindings", async () => {
    const document = await fixture("valid-rooted-decomposition.json");
    const tasks = array(document.tasks, "tasks");
    const task = structuredClone(mapping(tasks[0], "task"));
    const bindings = array(task.source_bindings, "source_bindings");
    bindings.push(structuredClone(mapping(bindings[0], "source binding")));

    expect(() => DevelopmentTask.fromMapping(task)).toThrow(
      "source_bindings must be unique",
    );
  });

  it("rejects duplicate task statements", async () => {
    const document = await fixture("valid-rooted-decomposition.json");
    const tasks = array(document.tasks, "tasks");
    const task = structuredClone(mapping(tasks[0], "task"));
    task.acceptance = ["same", "same"];

    expect(() => DevelopmentTask.fromMapping(task)).toThrow(
      "task acceptance values must be unique",
    );
  });

  it("rejects empty task non-goals", async () => {
    const document = await fixture("valid-rooted-decomposition.json");
    const tasks = array(document.tasks, "tasks");
    const task = structuredClone(mapping(tasks[0], "task"));
    task.non_goals = [];

    expect(() => DevelopmentTask.fromMapping(task)).toThrow(
      "task non_goals must be nonempty",
    );
  });

  it("rejects an opaque task value identifier", async () => {
    const document = await fixture("valid-rooted-decomposition.json");
    const tasks = array(document.tasks, "tasks");
    const task = structuredClone(mapping(tasks[0], "task"));
    task.value = "value-1";

    expect(() => DevelopmentTask.fromMapping(task)).toThrow(
      "task value must be a semantic local identifier",
    );
  });

  it("rejects an unsupported task estimate", async () => {
    const document = await fixture("valid-rooted-decomposition.json");
    const tasks = array(document.tasks, "tasks");
    const task = structuredClone(mapping(tasks[0], "task"));
    task.estimated_size = "tiny";

    expect(() => DevelopmentTask.fromMapping(task)).toThrow(
      "estimated_size is invalid",
    );
  });

  it("rejects an unsupported source role", () => {
    expect(
      () => new TaskSourceMaterial({
        sourceId: "requirements",
        role: "reference",
        repositoryPath: "requirements.txt",
        sha256: "0".repeat(64),
        byteCount: 0,
      }),
    ).toThrow("requirements_source");
  });

  it("rejects an empty source-binding label", () => {
    expect(
      () => new TaskSourceBinding({
        sourceId: "requirements",
        sourceLabel: "",
      }),
    ).toThrow("source_label");
  });

  it("rejects a reflexive decomposition edge", () => {
    expect(
      () => new TaskDecompositionEdge({
        parentTaskId: "same-task",
        childTaskId: "same-task",
        contribution: "Self contribution.",
      }),
    ).toThrow("decomposition edge must not be a self-edge");
  });

  it("rejects a reflexive dependency edge", () => {
    expect(
      () => new TaskDependencyEdge({
        prerequisiteTaskId: "same-task",
        prerequisiteOutput: "One output.",
        dependentTaskId: "same-task",
        dependentInput: "One output.",
        rationale: "Self dependency.",
      }),
    ).toThrow("dependency edge must not be a self-edge");
  });
});
