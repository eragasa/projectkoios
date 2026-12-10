import { createHash } from "node:crypto";
import path from "node:path";
import { DocumentSection, Paragraph, SemanticTranscript, SourceReference, Text, } from "#projectkoios/docs/semantic/index.js";
import { RepositoryWorktree } from "#projectkoios/repository/base.js";
import { TasksDocumentValidator } from "#projectkoios/tasks/docs/validator.js";
const TASK_SOURCE_ROOT = "specs/json/tasks";
const TASK_SCHEMA_PATH = "specs/json/tasks/schema/v0/schema.json";
const PROJECTION_VERSION = "repository-task-transcript:v1";
export class RepositoryTaskTranscriptRequest {
    worktree;
    sourcePath;
    constructor(values) {
        if (Object.getPrototypeOf(values.worktree) !== RepositoryWorktree.prototype) {
            throw new TypeError("worktree must be RepositoryWorktree");
        }
        if (typeof values.sourcePath !== "string" || values.sourcePath.length === 0) {
            throw new TypeError("sourcePath must be a nonempty string");
        }
        const normalized = path.posix.normalize(values.sourcePath);
        if (path.posix.isAbsolute(values.sourcePath)
            || normalized !== values.sourcePath
            || !normalized.startsWith(`${TASK_SOURCE_ROOT}/`)
            || normalized.split("/").includes("..")
            || normalized.split("/").includes("schema")
            || path.posix.extname(normalized) !== ".json") {
            throw new Error("sourcePath must name one Tasks JSON source beneath specs/json/tasks");
        }
        this.worktree = values.worktree;
        this.sourcePath = normalized;
        Object.freeze(this);
    }
}
export class RepositoryTaskTranscriptResult {
    sourceSha256;
    transcript;
    constructor(values) {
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
    async action(request) {
        if (Object.getPrototypeOf(request)
            !== RepositoryTaskTranscriptRequest.prototype) {
            throw new TypeError("request must be RepositoryTaskTranscriptRequest");
        }
        const validated = await new TasksDocumentValidator({
            repositoryRoot: request.worktree.root,
            schemaPath: TASK_SCHEMA_PATH,
            sourcePath: request.sourcePath,
        }).validate();
        const sourceSha256 = createHash("sha256")
            .update(validated.sourceBytes)
            .digest("hex");
        const sourceIdentity = `urn:projectkoios:repository-source:sha256:${sourceSha256}`;
        const spanId = `${request.sourcePath}#whole-file`;
        const sourceReference = new SourceReference({ sourceIdentity, spanId });
        const transcriptDigest = createHash("sha256")
            .update(`${PROJECTION_VERSION}\0${sourceIdentity}\0${validated.document.documentId}`, "utf8")
            .digest("hex");
        const transcriptIdentity = `urn:projectkoios:repository-task-transcript:sha256:${transcriptDigest}`;
        const document = validated.document;
        const sections = [
            new DocumentSection({
                id: "task-document-scope",
                title: "Task document scope",
                content: [
                    new Paragraph({
                        content: [
                            new Text({
                                value: `${document.title}. ${document.purpose} `
                                    + `Source document ${document.documentId} version `
                                    + `${document.documentVersion} has status ${document.status}.`,
                            }),
                        ],
                        sourceReferences: [sourceReference],
                    }),
                ],
                sourceReferences: [sourceReference],
            }),
            new DocumentSection({
                id: "requirements-sources",
                title: "Requirements sources",
                content: document.sourceMaterials,
                sourceReferences: [sourceReference],
            }),
            new DocumentSection({
                id: "tasks",
                title: "Tasks",
                content: document.tasks,
                sourceReferences: [sourceReference],
            }),
        ];
        if (document.decompositionEdges.length > 0) {
            sections.push(new DocumentSection({
                id: "decomposition",
                title: "Decomposition",
                content: document.decompositionEdges,
                sourceReferences: [sourceReference],
            }));
        }
        if (document.dependencyEdges.length > 0) {
            sections.push(new DocumentSection({
                id: "dependencies",
                title: "Dependencies",
                content: document.dependencyEdges,
                sourceReferences: [sourceReference],
            }));
        }
        return new RepositoryTaskTranscriptResult({
            sourceSha256,
            transcript: new SemanticTranscript({
                id: transcriptIdentity,
                title: document.title,
                sections,
                sourceIdentity,
                transcriptIdentity,
                provenance: [sourceReference],
                sourceSpanIds: [spanId],
                complete: false,
                limitations: [
                    "This diagnostic projection preserves canonical Task records and graph edges but does not authorize execution, acceptance, publication, or release.",
                    "Provenance currently identifies one whole-file source span rather than member-level byte ranges.",
                ],
            }),
        });
    }
}
