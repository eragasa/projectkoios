import path from "node:path";
import { SemanticTranscript } from "#projectkoios/docs/semantic/index.js";
import { RepositoryWorktree } from "#projectkoios/repository/base.js";
import { composeRepositoryTaskTranscript } from "#projectkoios/repository/console/projection.js";
import { TasksDocumentValidator } from "#projectkoios/tasks/docs/validator.js";

const TASK_SOURCE_ROOT = "specs/json/tasks";
const TASK_SCHEMA_PATH = "specs/json/tasks/schema/v0/schema.json";

export class RepositoryTaskTranscriptRequest {
  public readonly worktree: RepositoryWorktree;
  public readonly sourcePath: string;

  public constructor(values: Readonly<{
    worktree: RepositoryWorktree;
    sourcePath: string;
  }>) {
    if (Object.getPrototypeOf(values.worktree) !== RepositoryWorktree.prototype) {
      throw new TypeError("worktree must be RepositoryWorktree");
    }
    if (typeof values.sourcePath !== "string" || values.sourcePath.length === 0) {
      throw new TypeError("sourcePath must be a nonempty string");
    }
    const normalized = path.posix.normalize(values.sourcePath);
    if (
      path.posix.isAbsolute(values.sourcePath)
      || normalized !== values.sourcePath
      || !normalized.startsWith(`${TASK_SOURCE_ROOT}/`)
      || normalized.split("/").includes("..")
      || normalized.split("/").includes("schema")
      || path.posix.extname(normalized) !== ".json"
    ) {
      throw new Error(
        "sourcePath must name one Tasks JSON source beneath specs/json/tasks",
      );
    }
    this.worktree = values.worktree;
    this.sourcePath = normalized;
    Object.freeze(this);
  }
}

export class RepositoryTaskTranscriptResult {
  public readonly sourceSha256: string;
  public readonly transcript: SemanticTranscript;

  public constructor(values: Readonly<{
    sourceSha256: string;
    transcript: SemanticTranscript;
  }>) {
    if (!/^[0-9a-f]{64}$/u.test(values.sourceSha256)) {
      throw new Error("sourceSha256 must be lowercase hexadecimal");
    }
    if (Object.getPrototypeOf(values.transcript) !== SemanticTranscript.prototype) {
      throw new TypeError("transcript must be SemanticTranscript");
    }
    this.sourceSha256 = values.sourceSha256;
    this.transcript = values.transcript;
    Object.freeze(this);
  }
}

export class RepositoryTaskTranscriptComposer {
  public async action(
    request: RepositoryTaskTranscriptRequest,
  ): Promise<RepositoryTaskTranscriptResult> {
    if (
      Object.getPrototypeOf(request)
      !== RepositoryTaskTranscriptRequest.prototype
    ) {
      throw new TypeError("request must be RepositoryTaskTranscriptRequest");
    }
    const validated = await new TasksDocumentValidator({
      repositoryRoot: request.worktree.root,
      schemaPath: TASK_SCHEMA_PATH,
      sourcePath: request.sourcePath,
    }).validate();
    const projection = await composeRepositoryTaskTranscript({
      document: validated.document,
      sourceBytes: validated.sourceBytes,
      sourcePath: request.sourcePath,
    });
    return new RepositoryTaskTranscriptResult(projection);
  }
}
