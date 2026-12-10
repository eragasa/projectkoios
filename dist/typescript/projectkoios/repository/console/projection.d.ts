import { SemanticTranscript } from "#projectkoios/docs/semantic/index.js";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";
export interface RepositoryTaskTranscriptProjection {
    readonly sourceSha256: string;
    readonly transcript: SemanticTranscript;
}
export declare function composeRepositoryTaskTranscript(values: Readonly<{
    document: TasksDocumentIndex;
    sourceBytes: Uint8Array;
    sourcePath: string;
}>): Promise<RepositoryTaskTranscriptProjection>;
