import { SemanticTranscript } from "#projectkoios/docs/semantic/index.js";
import { RepositoryWorktree } from "#projectkoios/repository/base.js";
export declare class RepositoryTaskTranscriptRequest {
    readonly worktree: RepositoryWorktree;
    readonly sourcePath: string;
    constructor(values: Readonly<{
        worktree: RepositoryWorktree;
        sourcePath: string;
    }>);
}
export declare class RepositoryTaskTranscriptResult {
    readonly sourceSha256: string;
    readonly transcript: SemanticTranscript;
    constructor(values: Readonly<{
        sourceSha256: string;
        transcript: SemanticTranscript;
    }>);
}
export declare class RepositoryTaskTranscriptComposer {
    action(request: RepositoryTaskTranscriptRequest): Promise<RepositoryTaskTranscriptResult>;
}
