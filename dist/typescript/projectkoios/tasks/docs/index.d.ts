import { BaseTypedRecord } from "#projectkoios/serialization/records.js";
type JsonPrimitive = null | boolean | number | string;
interface JsonMapping {
    readonly [key: string]: JsonValue;
}
type JsonValue = JsonPrimitive | readonly JsonValue[] | JsonMapping;
export declare const MAX_SAFE_BYTE_COUNT = 9007199254740991;
export interface TaskSourceMaterialValues {
    readonly sourceId: string;
    readonly role: string;
    readonly repositoryPath: string;
    readonly sha256: string;
    readonly byteCount: number;
}
export declare class TaskSourceMaterial {
    readonly sourceId: string;
    readonly role: string;
    readonly repositoryPath: string;
    readonly sha256: string;
    readonly byteCount: number;
    constructor(values: TaskSourceMaterialValues);
    static fromMapping(values: unknown): TaskSourceMaterial;
    toMapping(): JsonMapping;
    private requireText;
}
export interface TaskSourceBindingValues {
    readonly sourceId: string;
    readonly sourceLabel: string;
}
export declare class TaskSourceBinding {
    readonly sourceId: string;
    readonly sourceLabel: string;
    constructor(values: TaskSourceBindingValues);
    static fromMapping(values: unknown): TaskSourceBinding;
    toMapping(): JsonMapping;
}
export type EstimatedTaskSize = "small" | "medium" | "large";
export interface DevelopmentTaskValues {
    readonly taskId: string;
    readonly title: string;
    readonly objective: string;
    readonly inputs: readonly string[];
    readonly outputs: readonly string[];
    readonly changes: readonly string[];
    readonly acceptance: readonly string[];
    readonly nonGoals: readonly string[];
    readonly value: string | null;
    readonly estimatedSize: string | null;
    readonly sourceBindings: readonly TaskSourceBinding[];
}
export declare class DevelopmentTask {
    readonly taskId: string;
    readonly title: string;
    readonly objective: string;
    readonly inputs: readonly string[];
    readonly outputs: readonly string[];
    readonly changes: readonly string[];
    readonly acceptance: readonly string[];
    readonly nonGoals: readonly string[];
    readonly value: string | null;
    readonly estimatedSize: EstimatedTaskSize | null;
    readonly sourceBindings: readonly TaskSourceBinding[];
    constructor(values: DevelopmentTaskValues);
    static fromMapping(values: unknown): DevelopmentTask;
    toMapping(): JsonMapping;
    private requireText;
    private requireUniqueText;
}
export interface TaskDecompositionEdgeValues {
    readonly parentTaskId: string;
    readonly childTaskId: string;
    readonly contribution: string;
}
export declare class TaskDecompositionEdge {
    readonly parentTaskId: string;
    readonly childTaskId: string;
    readonly contribution: string;
    constructor(values: TaskDecompositionEdgeValues);
    static fromMapping(values: unknown): TaskDecompositionEdge;
    toMapping(): JsonMapping;
}
export interface TaskDependencyEdgeValues {
    readonly prerequisiteTaskId: string;
    readonly prerequisiteOutput: string;
    readonly dependentTaskId: string;
    readonly dependentInput: string;
    readonly rationale: string;
}
export declare class TaskDependencyEdge {
    readonly prerequisiteTaskId: string;
    readonly prerequisiteOutput: string;
    readonly dependentTaskId: string;
    readonly dependentInput: string;
    readonly rationale: string;
    constructor(values: TaskDependencyEdgeValues);
    static fromMapping(values: unknown): TaskDependencyEdge;
    toMapping(): JsonMapping;
    private requireText;
}
export declare const TASK_SCHEMA_ID = "https://projectkoios.com/specs/json/tasks/schema/v0/schema.json";
export type TaskDocumentStatus = "Draft" | "Accepted" | "Superseded";
export interface TasksDocumentIndexValues {
    readonly schemaId: string;
    readonly schemaVersion: number;
    readonly documentId: string;
    readonly documentVersion: string;
    readonly status: string;
    readonly title: string;
    readonly purpose: string;
    readonly sourceMaterials: readonly TaskSourceMaterial[];
    readonly tasks: readonly DevelopmentTask[];
    readonly decompositionEdges: readonly TaskDecompositionEdge[];
    readonly dependencyEdges: readonly TaskDependencyEdge[];
}
export declare class TasksDocumentIndex extends BaseTypedRecord {
    readonly schemaId: string;
    readonly schemaVersion: 1;
    readonly documentId: string;
    readonly documentVersion: string;
    readonly status: TaskDocumentStatus;
    readonly title: string;
    readonly purpose: string;
    readonly sourceMaterials: readonly TaskSourceMaterial[];
    readonly tasks: readonly DevelopmentTask[];
    readonly decompositionEdges: readonly TaskDecompositionEdge[];
    readonly dependencyEdges: readonly TaskDependencyEdge[];
    constructor(values: TasksDocumentIndexValues);
    static fromMapping(values: unknown): TasksDocumentIndex;
    protected mapping(): JsonMapping;
    private requireText;
    private requireUnique;
    private validateSourceBindings;
    private validateDecomposition;
    private validateDependencies;
    private assertAcyclic;
}
export {};
