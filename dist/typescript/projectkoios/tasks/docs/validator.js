import { createHash } from "node:crypto";
import { lstat, readFile, realpath, stat } from "node:fs/promises";
import path from "node:path";
import { Ajv2020 } from "ajv/dist/2020.js";
import { TasksDocumentIndex, } from "./index.js";
import { parseTree, printParseErrorCode, } from "jsonc-parser";
const MAX_INPUT_BYTES = 1_000_000;
class StrictJsonObjectReader {
    read(bytes, label) {
        let text;
        try {
            text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
        }
        catch (error) {
            throw new Error(`${label} must be valid UTF-8`, { cause: error });
        }
        const errors = [];
        const root = parseTree(text, errors, {
            allowEmptyContent: false,
            allowTrailingComma: false,
            disallowComments: true,
        });
        if (errors.length > 0 || root === undefined) {
            const detail = errors
                .map((error) => `${printParseErrorCode(error.error)} at ${error.offset}`)
                .join("; ");
            throw new Error(`${label} is not strict JSON${detail.length > 0 ? `: ${detail}` : ""}`);
        }
        if (root.type !== "object") {
            throw new Error(`${label} root must be an object`);
        }
        this.rejectDuplicateMembers(root, label);
        const value = JSON.parse(text);
        if (!this.isMapping(value)) {
            throw new Error(`${label} root must be an object`);
        }
        return value;
    }
    rejectDuplicateMembers(node, label) {
        if (node.type === "object") {
            const observed = new Set();
            for (const property of node.children ?? []) {
                const keyNode = property.children?.[0];
                const valueNode = property.children?.[1];
                const key = keyNode?.value;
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
    isMapping(value) {
        return typeof value === "object" && value !== null && !Array.isArray(value);
    }
}
const strictJsonObjectReader = new StrictJsonObjectReader();
export class ValidatedTasksDocument {
    #sourceBytes;
    document;
    context;
    constructor(values) {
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
    get sourceBytes() {
        return new Uint8Array(this.#sourceBytes);
    }
}
export class TasksDocumentValidator {
    #repositoryRoot;
    #schemaPath;
    #sourcePath;
    constructor(values) {
        this.requirePath(values.repositoryRoot, "repositoryRoot");
        this.requirePath(values.schemaPath, "schemaPath");
        this.requirePath(values.sourcePath, "sourcePath");
        this.#repositoryRoot = path.resolve(values.repositoryRoot);
        this.#schemaPath = path.resolve(this.#repositoryRoot, values.schemaPath);
        this.#sourcePath = path.resolve(this.#repositoryRoot, values.sourcePath);
        Object.freeze(this);
    }
    async validate() {
        const repositoryRoot = await realpath(this.#repositoryRoot);
        const schemaPath = await this.containedFile(repositoryRoot, this.#schemaPath, "task schema");
        const sourcePath = await this.containedFile(repositoryRoot, this.#sourcePath, "task source");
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
    requirePath(value, label) {
        if (typeof value !== "string" || value.length === 0) {
            throw new TypeError(`${label} must be a nonempty string`);
        }
    }
    validationMessage(validate) {
        const detail = (validate.errors ?? [])
            .map((error) => `${error.instancePath || "/"} ${error.message ?? "is invalid"}`)
            .join("; ");
        return `task source does not conform to the task schema${detail.length > 0 ? `: ${detail}` : ""}`;
    }
    isInside(parent, child) {
        const relative = path.relative(parent, child);
        return relative === "" || (!relative.startsWith("..") && !path.isAbsolute(relative));
    }
    async containedFile(repositoryRoot, requestedPath, label) {
        const requestedMetadata = await lstat(requestedPath).catch((error) => {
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
        if (!metadata.isFile())
            throw new Error(`${label} must be a regular file`);
        return canonical;
    }
    async boundedBytes(filePath, label) {
        const metadata = await stat(filePath);
        if (metadata.size > MAX_INPUT_BYTES) {
            throw new Error(`${label} exceeds ${MAX_INPUT_BYTES} bytes`);
        }
        return readFile(filePath);
    }
    async validateSourceMaterial(repositoryRoot, source) {
        if (path.posix.isAbsolute(source.repositoryPath)
            || source.repositoryPath.split("/").includes("..")) {
            throw new Error("task source path must be repository-relative");
        }
        const sourcePath = await this.containedFile(repositoryRoot, path.join(repositoryRoot, ...source.repositoryPath.split("/")), "task source material");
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
