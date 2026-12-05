import { TasksDocumentIndex } from "./index.js";
export interface TasksDocumentValidationContext {
    readonly repositoryRoot: string;
    readonly schemaPath: string;
    readonly sourcePath: string;
}
export interface ValidatedTasksDocumentValues {
    readonly document: TasksDocumentIndex;
    readonly sourceBytes: Uint8Array;
    readonly context: TasksDocumentValidationContext;
}
export declare class ValidatedTasksDocument {
    #private;
    readonly document: TasksDocumentIndex;
    readonly context: TasksDocumentValidationContext;
    constructor(values: ValidatedTasksDocumentValues);
    get sourceBytes(): Uint8Array;
}
export interface TasksDocumentValidatorValues {
    readonly repositoryRoot: string;
    readonly schemaPath: string;
    readonly sourcePath: string;
}
export declare class TasksDocumentValidator {
    #private;
    constructor(values: TasksDocumentValidatorValues);
    validate(): Promise<ValidatedTasksDocument>;
    private requirePath;
    private validationMessage;
    private isInside;
    private containedFile;
    private boundedBytes;
    private validateSourceMaterial;
}
