import { RepositoryWorktree } from "#projectkoios/repository/base.js";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";
export declare class RepositoryWorktreeSnapshot {
    readonly worktree: RepositoryWorktree;
    readonly tasks: readonly TasksDocumentIndex[];
    constructor(values: Readonly<{
        worktree: RepositoryWorktree;
        tasks: readonly TasksDocumentIndex[];
    }>);
}
