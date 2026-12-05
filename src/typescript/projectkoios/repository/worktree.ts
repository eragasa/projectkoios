import {
  RepositoryWorktree,
} from "#projectkoios/repository/base.js";
import {
  TasksDocumentIndex,
} from "#projectkoios/tasks/docs/index.js";

export class RepositoryWorktreeSnapshot {
  public readonly worktree: RepositoryWorktree;
  public readonly tasks: readonly TasksDocumentIndex[];

  public constructor(values: Readonly<{
    worktree: RepositoryWorktree;
    tasks: readonly TasksDocumentIndex[];
  }>) {
    if (Object.getPrototypeOf(values.worktree) !== RepositoryWorktree.prototype) {
      throw new TypeError("worktree must be RepositoryWorktree");
    }
    const candidate: unknown = values.tasks;
    if (!Array.isArray(candidate)) {
      throw new TypeError("tasks must be an array");
    }
    if (
      !values.tasks.every(
        (task) => Object.getPrototypeOf(task) === TasksDocumentIndex.prototype,
      )
    ) {
      throw new TypeError("tasks must contain TasksDocumentIndex values");
    }
    const documentIds = values.tasks.map((task) => task.documentId);
    if (new Set(documentIds).size !== documentIds.length) {
      throw new Error("task document IDs must be unique");
    }
    this.worktree = values.worktree;
    this.tasks = Object.freeze([...values.tasks]);
    Object.freeze(this);
  }
}
