import { BaseTypedRecord } from "#projectkoios/serialization/records.js";
class TaskMappingReader {
    #values;
    constructor(values) {
        if (!this.isMapping(values)) {
            throw new TypeError("task values must be a mapping");
        }
        this.#values = values;
    }
    requireKeys(expected, label) {
        const actual = Object.keys(this.#values);
        if (actual.length !== expected.length
            || actual.some((key) => !expected.includes(key))) {
            throw new Error(`${label} fields must be exact`);
        }
    }
    string(name, label) {
        const value = this.#values[name];
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`${label} must be a nonempty string`);
        }
        return value;
    }
    optionalString(name, label) {
        const value = this.#values[name];
        if (value === null)
            return null;
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`${label} must be null or a nonempty string`);
        }
        return value;
    }
    integer(name, label) {
        const value = this.#values[name];
        if (typeof value !== "number" || !Number.isSafeInteger(value)) {
            throw new TypeError(`${label} must be an integer`);
        }
        return value;
    }
    stringArray(name, label) {
        const value = this.#values[name];
        if (!Array.isArray(value)) {
            throw new TypeError(`${label} must be a list of nonempty strings`);
        }
        const items = value;
        const strings = [];
        for (const item of items) {
            if (typeof item !== "string" || item.length === 0) {
                throw new TypeError(`${label} must be a list of nonempty strings`);
            }
            strings.push(item);
        }
        return Object.freeze(strings);
    }
    mappings(name, label) {
        const value = this.#values[name];
        if (!Array.isArray(value)) {
            throw new TypeError(`${label} must be a list of mappings`);
        }
        const items = value;
        const mappings = [];
        for (const item of items) {
            if (!this.isMapping(item)) {
                throw new TypeError(`${label} must be a list of mappings`);
            }
            mappings.push(item);
        }
        return Object.freeze(mappings);
    }
    isMapping(value) {
        return typeof value === "object" && value !== null && !Array.isArray(value);
    }
}
class TaskIdentifierValidator {
    #documentIdPattern = /^projectkoios\.tasks\.[a-z][a-z0-9]*(?:[.-][a-z0-9]+)*$/;
    #localIdPattern = /^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$/;
    #genericCounterPattern = /^.*-[0-9]+$/;
    #uuidPattern = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
    #hashIdentifierPattern = /^[0-9a-f]{32,80}$/;
    localId(value, label) {
        if (!this.#localIdPattern.test(value)
            || this.#genericCounterPattern.test(value)
            || this.#uuidPattern.test(value)
            || this.#hashIdentifierPattern.test(value)) {
            throw new Error(`${label} must be a semantic local identifier`);
        }
    }
    documentId(value) {
        if (!this.#documentIdPattern.test(value)
            || this.#genericCounterPattern.test(value)
            || this.#uuidPattern.test(value)
            || this.#hashIdentifierPattern.test(value)) {
            throw new Error("document_id must be a semantic projectkoios.tasks identifier");
        }
    }
}
const taskIdentifierValidator = new TaskIdentifierValidator();
export const MAX_SAFE_BYTE_COUNT = 9_007_199_254_740_991;
export class TaskSourceMaterial {
    sourceId;
    role;
    repositoryPath;
    sha256;
    byteCount;
    constructor(values) {
        taskIdentifierValidator.localId(values.sourceId, "source_id");
        if (values.role !== "requirements_source") {
            throw new Error("source role must be requirements_source");
        }
        this.requireText(values.repositoryPath, "source repository_path");
        if (!/^[0-9a-f]{64}$/.test(values.sha256)) {
            throw new Error("source sha256 must be a lowercase SHA-256 digest");
        }
        if (!Number.isSafeInteger(values.byteCount)
            || values.byteCount < 0
            || values.byteCount > MAX_SAFE_BYTE_COUNT) {
            throw new Error("source byte_count must be a nonnegative safe integer");
        }
        this.sourceId = values.sourceId;
        this.role = values.role;
        this.repositoryPath = values.repositoryPath;
        this.sha256 = values.sha256;
        this.byteCount = values.byteCount;
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys(["source_id", "role", "repository_path", "sha256", "byte_count"], "task source material");
        return new TaskSourceMaterial({
            sourceId: reader.string("source_id", "source_id"),
            role: reader.string("role", "source role"),
            repositoryPath: reader.string("repository_path", "source repository_path"),
            sha256: reader.string("sha256", "source sha256"),
            byteCount: reader.integer("byte_count", "source byte_count"),
        });
    }
    toMapping() {
        return {
            source_id: this.sourceId,
            role: this.role,
            repository_path: this.repositoryPath,
            sha256: this.sha256,
            byte_count: this.byteCount,
        };
    }
    requireText(value, label) {
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`${label} must be a nonempty string`);
        }
    }
}
export class TaskSourceBinding {
    sourceId;
    sourceLabel;
    constructor(values) {
        taskIdentifierValidator.localId(values.sourceId, "source_id");
        if (typeof values.sourceLabel !== "string" || values.sourceLabel.length === 0) {
            throw new TypeError("source_label must be a nonempty string");
        }
        this.sourceId = values.sourceId;
        this.sourceLabel = values.sourceLabel;
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys(["source_id", "source_label"], "task source binding");
        return new TaskSourceBinding({
            sourceId: reader.string("source_id", "source_id"),
            sourceLabel: reader.string("source_label", "source_label"),
        });
    }
    toMapping() {
        return {
            source_id: this.sourceId,
            source_label: this.sourceLabel,
        };
    }
}
export class DevelopmentTask {
    taskId;
    title;
    objective;
    inputs;
    outputs;
    changes;
    acceptance;
    nonGoals;
    value;
    estimatedSize;
    sourceBindings;
    constructor(values) {
        taskIdentifierValidator.localId(values.taskId, "task_id");
        this.requireText(values.title, "task title");
        this.requireText(values.objective, "task objective");
        this.inputs = this.requireUniqueText(values.inputs, "task inputs");
        this.outputs = this.requireUniqueText(values.outputs, "task outputs");
        this.changes = this.requireUniqueText(values.changes, "task changes");
        this.acceptance = this.requireUniqueText(values.acceptance, "task acceptance");
        this.nonGoals = this.requireUniqueText(values.nonGoals, "task non_goals");
        if (this.nonGoals.length === 0) {
            throw new Error("task non_goals must be nonempty");
        }
        if (values.value !== null) {
            taskIdentifierValidator.localId(values.value, "task value");
        }
        if (values.estimatedSize !== null
            && values.estimatedSize !== "small"
            && values.estimatedSize !== "medium"
            && values.estimatedSize !== "large") {
            throw new Error("estimated_size is invalid");
        }
        if (!Array.isArray(values.sourceBindings) || values.sourceBindings.length === 0) {
            throw new Error("task source_bindings must be nonempty");
        }
        if (!values.sourceBindings.every((value) => value instanceof TaskSourceBinding)) {
            throw new TypeError("task source_bindings values must be TaskSourceBinding");
        }
        const identities = values.sourceBindings.map((binding) => `${binding.sourceId}\u0000${binding.sourceLabel}`);
        if (new Set(identities).size !== identities.length) {
            throw new Error("task source_bindings must be unique");
        }
        this.taskId = values.taskId;
        this.title = values.title;
        this.objective = values.objective;
        this.value = values.value;
        this.estimatedSize = values.estimatedSize;
        this.sourceBindings = Object.freeze([...values.sourceBindings]);
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys([
            "task_id",
            "title",
            "objective",
            "inputs",
            "outputs",
            "changes",
            "acceptance",
            "non_goals",
            "value",
            "estimated_size",
            "source_bindings",
        ], "development task");
        return new DevelopmentTask({
            taskId: reader.string("task_id", "task_id"),
            title: reader.string("title", "task title"),
            objective: reader.string("objective", "task objective"),
            inputs: reader.stringArray("inputs", "task inputs"),
            outputs: reader.stringArray("outputs", "task outputs"),
            changes: reader.stringArray("changes", "task changes"),
            acceptance: reader.stringArray("acceptance", "task acceptance"),
            nonGoals: reader.stringArray("non_goals", "task non_goals"),
            value: reader.optionalString("value", "task value"),
            estimatedSize: reader.optionalString("estimated_size", "estimated_size"),
            sourceBindings: reader
                .mappings("source_bindings", "task source_bindings")
                .map((value) => TaskSourceBinding.fromMapping(value)),
        });
    }
    toMapping() {
        return {
            task_id: this.taskId,
            title: this.title,
            objective: this.objective,
            inputs: [...this.inputs],
            outputs: [...this.outputs],
            changes: [...this.changes],
            acceptance: [...this.acceptance],
            non_goals: [...this.nonGoals],
            value: this.value,
            estimated_size: this.estimatedSize,
            source_bindings: this.sourceBindings.map((binding) => binding.toMapping()),
        };
    }
    requireText(value, label) {
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`${label} must be a nonempty string`);
        }
    }
    requireUniqueText(values, label) {
        const candidate = values;
        if (!Array.isArray(candidate)) {
            throw new TypeError(`${label} must be an array`);
        }
        const items = candidate;
        const strings = [];
        for (const item of items) {
            this.requireText(item, `${label} value`);
            strings.push(item);
        }
        if (new Set(strings).size !== strings.length) {
            throw new Error(`${label} values must be unique`);
        }
        return Object.freeze(strings);
    }
}
export class TaskDecompositionEdge {
    parentTaskId;
    childTaskId;
    contribution;
    constructor(values) {
        taskIdentifierValidator.localId(values.parentTaskId, "parent_task_id");
        taskIdentifierValidator.localId(values.childTaskId, "child_task_id");
        if (values.parentTaskId === values.childTaskId) {
            throw new Error("decomposition edge must not be a self-edge");
        }
        if (typeof values.contribution !== "string" || values.contribution.length === 0) {
            throw new TypeError("decomposition contribution must be nonempty");
        }
        this.parentTaskId = values.parentTaskId;
        this.childTaskId = values.childTaskId;
        this.contribution = values.contribution;
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys(["parent_task_id", "child_task_id", "contribution"], "task decomposition edge");
        return new TaskDecompositionEdge({
            parentTaskId: reader.string("parent_task_id", "parent_task_id"),
            childTaskId: reader.string("child_task_id", "child_task_id"),
            contribution: reader.string("contribution", "decomposition contribution"),
        });
    }
    toMapping() {
        return {
            parent_task_id: this.parentTaskId,
            child_task_id: this.childTaskId,
            contribution: this.contribution,
        };
    }
}
export class TaskDependencyEdge {
    prerequisiteTaskId;
    prerequisiteOutput;
    dependentTaskId;
    dependentInput;
    rationale;
    constructor(values) {
        taskIdentifierValidator.localId(values.prerequisiteTaskId, "prerequisite_task_id");
        taskIdentifierValidator.localId(values.dependentTaskId, "dependent_task_id");
        if (values.prerequisiteTaskId === values.dependentTaskId) {
            throw new Error("dependency edge must not be a self-edge");
        }
        this.requireText(values.prerequisiteOutput, "prerequisite_output");
        this.requireText(values.dependentInput, "dependent_input");
        this.requireText(values.rationale, "rationale");
        this.prerequisiteTaskId = values.prerequisiteTaskId;
        this.prerequisiteOutput = values.prerequisiteOutput;
        this.dependentTaskId = values.dependentTaskId;
        this.dependentInput = values.dependentInput;
        this.rationale = values.rationale;
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys([
            "prerequisite_task_id",
            "prerequisite_output",
            "dependent_task_id",
            "dependent_input",
            "rationale",
        ], "task dependency edge");
        return new TaskDependencyEdge({
            prerequisiteTaskId: reader.string("prerequisite_task_id", "prerequisite_task_id"),
            prerequisiteOutput: reader.string("prerequisite_output", "prerequisite_output"),
            dependentTaskId: reader.string("dependent_task_id", "dependent_task_id"),
            dependentInput: reader.string("dependent_input", "dependent_input"),
            rationale: reader.string("rationale", "dependency rationale"),
        });
    }
    toMapping() {
        return {
            prerequisite_task_id: this.prerequisiteTaskId,
            prerequisite_output: this.prerequisiteOutput,
            dependent_task_id: this.dependentTaskId,
            dependent_input: this.dependentInput,
            rationale: this.rationale,
        };
    }
    requireText(value, label) {
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`dependency ${label} must be nonempty`);
        }
    }
}
export const TASK_SCHEMA_ID = "https://projectkoios.com/specs/json/tasks/schema/v0/schema.json";
export class TasksDocumentIndex extends BaseTypedRecord {
    schemaId;
    schemaVersion;
    documentId;
    documentVersion;
    status;
    title;
    purpose;
    sourceMaterials;
    tasks;
    decompositionEdges;
    dependencyEdges;
    constructor(values) {
        super();
        if (values.schemaId !== TASK_SCHEMA_ID) {
            throw new Error("task schema identity is invalid");
        }
        if (values.schemaVersion !== 1) {
            throw new Error("task schema_version must be 1");
        }
        taskIdentifierValidator.documentId(values.documentId);
        this.requireText(values.documentVersion, "document_version");
        this.requireText(values.status, "status");
        this.requireText(values.title, "title");
        this.requireText(values.purpose, "purpose");
        if (values.status !== "Draft"
            && values.status !== "Accepted"
            && values.status !== "Superseded") {
            throw new Error("task document status is invalid");
        }
        if (!Array.isArray(values.sourceMaterials)
            || !values.sourceMaterials.every((value) => value instanceof TaskSourceMaterial)) {
            throw new TypeError("task source_materials values have the wrong type");
        }
        if (!Array.isArray(values.tasks)
            || !values.tasks.every((value) => value instanceof DevelopmentTask)) {
            throw new TypeError("task document tasks values have the wrong type");
        }
        if (!Array.isArray(values.decompositionEdges)
            || !values.decompositionEdges.every((value) => value instanceof TaskDecompositionEdge)) {
            throw new TypeError("decomposition_edges values have the wrong type");
        }
        if (!Array.isArray(values.dependencyEdges)
            || !values.dependencyEdges.every((value) => value instanceof TaskDependencyEdge)) {
            throw new TypeError("dependency_edges values have the wrong type");
        }
        if (values.sourceMaterials.length === 0) {
            throw new Error("task source_materials must be nonempty");
        }
        if (values.tasks.length === 0) {
            throw new Error("task document tasks must be nonempty");
        }
        this.requireUnique(values.sourceMaterials.map((source) => source.sourceId), "task source_ids");
        this.requireUnique(values.tasks.map((task) => task.taskId), "task_ids");
        this.validateSourceBindings(values);
        this.validateDecomposition(values);
        this.validateDependencies(values);
        this.schemaId = values.schemaId;
        this.schemaVersion = 1;
        this.documentId = values.documentId;
        this.documentVersion = values.documentVersion;
        this.status = values.status;
        this.title = values.title;
        this.purpose = values.purpose;
        this.sourceMaterials = Object.freeze([...values.sourceMaterials]);
        this.tasks = Object.freeze([...values.tasks]);
        this.decompositionEdges = Object.freeze([...values.decompositionEdges]);
        this.dependencyEdges = Object.freeze([...values.dependencyEdges]);
        Object.freeze(this);
    }
    static fromMapping(values) {
        const reader = new TaskMappingReader(values);
        reader.requireKeys([
            "$schema",
            "schema_version",
            "document_id",
            "document_version",
            "status",
            "title",
            "purpose",
            "source_materials",
            "tasks",
            "decomposition_edges",
            "dependency_edges",
        ], "task document");
        return new TasksDocumentIndex({
            schemaId: reader.string("$schema", "task schema"),
            schemaVersion: reader.integer("schema_version", "schema_version"),
            documentId: reader.string("document_id", "document_id"),
            documentVersion: reader.string("document_version", "document_version"),
            status: reader.string("status", "status"),
            title: reader.string("title", "title"),
            purpose: reader.string("purpose", "purpose"),
            sourceMaterials: reader
                .mappings("source_materials", "task source_materials")
                .map((value) => TaskSourceMaterial.fromMapping(value)),
            tasks: reader
                .mappings("tasks", "tasks")
                .map((value) => DevelopmentTask.fromMapping(value)),
            decompositionEdges: reader
                .mappings("decomposition_edges", "decomposition_edges")
                .map((value) => TaskDecompositionEdge.fromMapping(value)),
            dependencyEdges: reader
                .mappings("dependency_edges", "dependency_edges")
                .map((value) => TaskDependencyEdge.fromMapping(value)),
        });
    }
    toMapping() {
        return {
            $schema: this.schemaId,
            schema_version: this.schemaVersion,
            document_id: this.documentId,
            document_version: this.documentVersion,
            status: this.status,
            title: this.title,
            purpose: this.purpose,
            source_materials: this.sourceMaterials.map((source) => source.toMapping()),
            tasks: this.tasks.map((task) => task.toMapping()),
            decomposition_edges: this.decompositionEdges.map((edge) => edge.toMapping()),
            dependency_edges: this.dependencyEdges.map((edge) => edge.toMapping()),
        };
    }
    requireText(value, label) {
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`task document ${label} must be nonempty`);
        }
    }
    requireUnique(values, label) {
        if (new Set(values).size !== values.length) {
            throw new Error(`${label} must be unique`);
        }
    }
    validateSourceBindings(values) {
        const sourceIds = new Set(values.sourceMaterials.map((source) => source.sourceId));
        for (const task of values.tasks) {
            for (const binding of task.sourceBindings) {
                if (!sourceIds.has(binding.sourceId)) {
                    throw new Error("task source binding must resolve to source_materials");
                }
            }
        }
    }
    validateDecomposition(values) {
        const taskIds = new Set(values.tasks.map((task) => task.taskId));
        const pairs = [];
        for (const edge of values.decompositionEdges) {
            if (!taskIds.has(edge.parentTaskId) || !taskIds.has(edge.childTaskId)) {
                throw new Error("decomposition endpoints must resolve to tasks");
            }
            pairs.push([edge.parentTaskId, edge.childTaskId]);
        }
        this.requireUnique(pairs.map(([parent, child]) => `${parent}\u0000${child}`), "decomposition endpoint pairs");
        this.assertAcyclic(pairs, "decomposition");
        const childIds = new Set(pairs.map(([, child]) => child));
        const rootIds = [...taskIds].filter((taskId) => !childIds.has(taskId));
        if (rootIds.length !== 1) {
            throw new Error("decomposition must contain exactly one root task");
        }
        const childrenByParent = new Map();
        for (const [parent, child] of pairs) {
            const children = childrenByParent.get(parent) ?? new Set();
            children.add(child);
            childrenByParent.set(parent, children);
        }
        for (const children of childrenByParent.values()) {
            if (children.size < 2) {
                throw new Error("each decomposed task must have at least two children");
            }
        }
        const rootId = rootIds[0];
        if (rootId === undefined) {
            throw new Error("decomposition must contain exactly one root task");
        }
        const reachable = new Set([rootId]);
        const pending = [rootId];
        while (pending.length > 0) {
            const parent = pending.pop();
            if (parent === undefined)
                break;
            for (const child of childrenByParent.get(parent) ?? []) {
                if (!reachable.has(child)) {
                    reachable.add(child);
                    pending.push(child);
                }
            }
        }
        if (reachable.size !== taskIds.size) {
            throw new Error("every task must be reachable from the root task");
        }
    }
    validateDependencies(values) {
        const taskById = new Map(values.tasks.map((task) => [task.taskId, task]));
        const pairs = [];
        for (const edge of values.dependencyEdges) {
            const prerequisite = taskById.get(edge.prerequisiteTaskId);
            const dependent = taskById.get(edge.dependentTaskId);
            if (prerequisite === undefined || dependent === undefined) {
                throw new Error("dependency endpoints must resolve to tasks");
            }
            if (!prerequisite.outputs.includes(edge.prerequisiteOutput)) {
                throw new Error("dependency prerequisite_output must match task outputs");
            }
            if (!dependent.inputs.includes(edge.dependentInput)) {
                throw new Error("dependency dependent_input must match task inputs");
            }
            pairs.push([edge.prerequisiteTaskId, edge.dependentTaskId]);
        }
        this.requireUnique(pairs.map(([prerequisite, dependent]) => `${prerequisite}\u0000${dependent}`), "dependency endpoint pairs");
        this.assertAcyclic(pairs, "dependency");
    }
    assertAcyclic(edges, label) {
        const adjacency = new Map();
        const indegree = new Map();
        for (const [source, target] of edges) {
            const targets = adjacency.get(source) ?? new Set();
            targets.add(target);
            adjacency.set(source, targets);
            if (!adjacency.has(target))
                adjacency.set(target, new Set());
            if (!indegree.has(source))
                indegree.set(source, 0);
            indegree.set(target, (indegree.get(target) ?? 0) + 1);
        }
        const ready = [...indegree]
            .filter(([, degree]) => degree === 0)
            .map(([node]) => node);
        let visited = 0;
        while (ready.length > 0) {
            const node = ready.pop();
            if (node === undefined)
                break;
            visited += 1;
            for (const target of adjacency.get(node) ?? []) {
                const degree = (indegree.get(target) ?? 0) - 1;
                indegree.set(target, degree);
                if (degree === 0)
                    ready.push(target);
            }
        }
        if (visited !== indegree.size) {
            throw new Error(`${label} graph must be acyclic`);
        }
    }
}
