import { createHash } from "node:crypto";
import { lstat, readFile, realpath, stat } from "node:fs/promises";
import path from "node:path";
import { Ajv2020, type ErrorObject, type ValidateFunction } from "ajv/dist/2020.js";
import {
  type TaskSourceMaterial,
  TasksDocumentIndex,
} from "./index.js";
import {
  type Node,
  type ParseError,
  parseTree,
  printParseErrorCode,
} from "jsonc-parser";

const MAX_INPUT_BYTES = 1_000_000;

class StrictJsonObjectReader {
  public read(bytes: Uint8Array, label: string): Readonly<Record<string, unknown>> {
    let text: string;
    try {
      text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
    } catch (error: unknown) {
      throw new Error(`${label} must be valid UTF-8`, { cause: error });
    }
    const errors: ParseError[] = [];
    const root = parseTree(text, errors, {
      allowEmptyContent: false,
      allowTrailingComma: false,
      disallowComments: true,
    });
    if (errors.length > 0 || root === undefined) {
      const detail = errors
        .map((error) => `${printParseErrorCode(error.error)} at ${error.offset}`)
        .join("; ");
      throw new Error(
        `${label} is not strict JSON${detail.length > 0 ? `: ${detail}` : ""}`,
      );
    }
    if (root.type !== "object") {
      throw new Error(`${label} root must be an object`);
    }
    this.rejectDuplicateMembers(root, label);
    const value: unknown = JSON.parse(text);
    if (!this.isMapping(value)) {
      throw new Error(`${label} root must be an object`);
    }
    return value;
  }

  private rejectDuplicateMembers(node: Node, label: string): void {
    if (node.type === "object") {
      const observed = new Set<string>();
      for (const property of node.children ?? []) {
        const keyNode = property.children?.[0];
        const valueNode = property.children?.[1];
        const key: unknown = keyNode?.value;
        if (typeof key !== "string" || valueNode === undefined) {
          throw new Error(`${label} contains a malformed JSON member`);
        }
        if (observed.has(key)) {
          throw new Error(`${label} contains duplicate JSON member: ${key}`);
        }
        observed.add(key);
        this.rejectDuplicateMembers(valueNode, label);
      }
      return;
    }
    if (node.type === "array") {
      for (const child of node.children ?? []) {
        this.rejectDuplicateMembers(child, label);
      }
    }
  }

  private isMapping(value: unknown): value is Readonly<Record<string, unknown>> {
    return typeof value === "object" && value !== null && !Array.isArray(value);
  }
}

const strictJsonObjectReader = new StrictJsonObjectReader();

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

export class ValidatedTasksDocument {
  readonly #sourceBytes: Uint8Array;
  public readonly document: TasksDocumentIndex;
  public readonly context: TasksDocumentValidationContext;

  public constructor(values: ValidatedTasksDocumentValues) {
    if (!(values.document instanceof TasksDocumentIndex)) {
      throw new TypeError("document must be TasksDocumentIndex");
    }
    if (!(values.sourceBytes instanceof Uint8Array)) {
      throw new TypeError("sourceBytes must be Uint8Array");
    }
    for (const [label, value] of Object.entries(values.context)) {
      if (typeof value !== "string" || value.length === 0) {
        throw new TypeError(`validation context ${label} must be nonempty`);
      }
    }
    this.document = values.document;
    this.#sourceBytes = new Uint8Array(values.sourceBytes);
    this.context = Object.freeze({ ...values.context });
    Object.freeze(this);
  }

  public get sourceBytes(): Uint8Array {
    return new Uint8Array(this.#sourceBytes);
  }
}

export interface TasksDocumentValidatorValues {
  readonly repositoryRoot: string;
  readonly schemaPath: string;
  readonly sourcePath: string;
}

export class TasksDocumentValidator {
  readonly #repositoryRoot: string;
  readonly #schemaPath: string;
  readonly #sourcePath: string;

  public constructor(values: TasksDocumentValidatorValues) {
    this.requirePath(values.repositoryRoot, "repositoryRoot");
    this.requirePath(values.schemaPath, "schemaPath");
    this.requirePath(values.sourcePath, "sourcePath");
    this.#repositoryRoot = path.resolve(values.repositoryRoot);
    this.#schemaPath = path.resolve(this.#repositoryRoot, values.schemaPath);
    this.#sourcePath = path.resolve(this.#repositoryRoot, values.sourcePath);
    Object.freeze(this);
  }

  public async validate(): Promise<ValidatedTasksDocument> {
    const repositoryRoot = await realpath(this.#repositoryRoot);
    const schemaPath = await this.containedFile(
      repositoryRoot,
      this.#schemaPath,
      "task schema",
    );
    const sourcePath = await this.containedFile(
      repositoryRoot,
      this.#sourcePath,
      "task source",
    );
    const schemaBytes = await this.boundedBytes(schemaPath, "task schema");
    const sourceBytes = await this.boundedBytes(sourcePath, "task source");
    const schema = strictJsonObjectReader.read(schemaBytes, "task schema");
    const source = strictJsonObjectReader.read(sourceBytes, "task source");
    const validate = new Ajv2020({ allErrors: true, strict: false }).compile(schema);
    if (!validate(source)) {
      throw new Error(this.validationMessage(validate));
    }
    const document = TasksDocumentIndex.fromJson(sourceBytes);
    for (const sourceMaterial of document.sourceMaterials) {
      await this.validateSourceMaterial(repositoryRoot, sourceMaterial);
    }
    return new ValidatedTasksDocument({
      document,
      sourceBytes,
      context: {
        repositoryRoot,
        schemaPath,
        sourcePath,
      },
    });
  }

  private requirePath(value: unknown, label: string): asserts value is string {
    if (typeof value !== "string" || value.length === 0) {
      throw new TypeError(`${label} must be a nonempty string`);
    }
  }

  private validationMessage(validate: ValidateFunction): string {
    const detail = (validate.errors ?? [])
      .map(
        (error: ErrorObject) =>
          `${error.instancePath || "/"} ${error.message ?? "is invalid"}`,
      )
      .join("; ");
    return `task source does not conform to the task schema${
      detail.length > 0 ? `: ${detail}` : ""
    }`;
  }

  private isInside(parent: string, child: string): boolean {
    const relative = path.relative(parent, child);
    return relative === "" || (!relative.startsWith("..") && !path.isAbsolute(relative));
  }

  private async containedFile(
    repositoryRoot: string,
    requestedPath: string,
    label: string,
  ): Promise<string> {
    const requestedMetadata = await lstat(requestedPath).catch((error: unknown) => {
      throw new Error(`${label} does not exist`, { cause: error });
    });
    if (requestedMetadata.isSymbolicLink()) {
      throw new Error(`${label} must not be a symbolic link`);
    }
    const canonical = await realpath(requestedPath);
    if (!this.isInside(repositoryRoot, canonical)) {
      throw new Error(`${label} must remain inside the repository`);
    }
    const metadata = await stat(canonical);
    if (!metadata.isFile()) throw new Error(`${label} must be a regular file`);
    return canonical;
  }

  private async boundedBytes(filePath: string, label: string): Promise<Uint8Array> {
    const metadata = await stat(filePath);
    if (metadata.size > MAX_INPUT_BYTES) {
      throw new Error(`${label} exceeds ${MAX_INPUT_BYTES} bytes`);
    }
    return readFile(filePath);
  }

  private async validateSourceMaterial(
    repositoryRoot: string,
    source: TaskSourceMaterial,
  ): Promise<void> {
    if (
      path.posix.isAbsolute(source.repositoryPath)
      || source.repositoryPath.split("/").includes("..")
    ) {
      throw new Error("task source path must be repository-relative");
    }
    const sourcePath = await this.containedFile(
      repositoryRoot,
      path.join(repositoryRoot, ...source.repositoryPath.split("/")),
      "task source material",
    );
    const sourceBytes = await readFile(sourcePath);
    if (sourceBytes.length !== source.byteCount) {
      throw new Error("task source byte_count does not match source");
    }
    const sourceSha256 = createHash("sha256").update(sourceBytes).digest("hex");
    if (sourceSha256 !== source.sha256) {
      throw new Error("task source sha256 does not match source");
    }
  }
}
