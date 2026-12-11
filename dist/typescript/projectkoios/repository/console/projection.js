import { DocumentSection, Paragraph, SemanticTranscript, SourceReference, Text, } from "#projectkoios/docs/semantic/index.js";
import { TasksDocumentIndex } from "#projectkoios/tasks/docs/index.js";
const PROJECTION_VERSION = "repository-task-transcript:v1";
async function sha256Hex(bytes) {
    const digest = await globalThis.crypto.subtle.digest("SHA-256", Uint8Array.from(bytes).buffer);
    return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, "0")).join("");
}
export async function composeRepositoryTaskTranscript(values) {
    if (Object.getPrototypeOf(values.document) !== TasksDocumentIndex.prototype) {
        throw new TypeError("document must be TasksDocumentIndex");
    }
    if (!(values.sourceBytes instanceof Uint8Array) || values.sourceBytes.length === 0) {
        throw new TypeError("sourceBytes must be a nonempty Uint8Array");
    }
    if (typeof values.sourcePath !== "string" || values.sourcePath.length === 0) {
        throw new TypeError("sourcePath must be a nonempty string");
    }
    const sourceSha256 = await sha256Hex(values.sourceBytes);
    const sourceIdentity = `urn:projectkoios:repository-source:sha256:${sourceSha256}`;
    const spanId = `${values.sourcePath}#whole-file`;
    const sourceReference = new SourceReference({ sourceIdentity, spanId });
    const transcriptDigest = await sha256Hex(new TextEncoder().encode(`${PROJECTION_VERSION}\0${sourceIdentity}\0${values.document.documentId}`));
    const transcriptIdentity = `urn:projectkoios:repository-task-transcript:sha256:${transcriptDigest}`;
    const sections = [
        new DocumentSection({
            id: "task-document-scope",
            title: "Task document scope",
            content: [
                new Paragraph({
                    content: [
                        new Text({
                            value: `${values.document.title}. ${values.document.purpose} `
                                + `Source document ${values.document.documentId} version `
                                + `${values.document.documentVersion} has status `
                                + `${values.document.status}.`,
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
            content: values.document.sourceMaterials,
            sourceReferences: [sourceReference],
        }),
        new DocumentSection({
            id: "tasks",
            title: "Tasks",
            content: values.document.tasks,
            sourceReferences: [sourceReference],
        }),
    ];
    if (values.document.decompositionEdges.length > 0) {
        sections.push(new DocumentSection({
            id: "decomposition",
            title: "Decomposition",
            content: values.document.decompositionEdges,
            sourceReferences: [sourceReference],
        }));
    }
    if (values.document.dependencyEdges.length > 0) {
        sections.push(new DocumentSection({
            id: "dependencies",
            title: "Dependencies",
            content: values.document.dependencyEdges,
            sourceReferences: [sourceReference],
        }));
    }
    return Object.freeze({
        sourceSha256,
        transcript: new SemanticTranscript({
            id: transcriptIdentity,
            title: values.document.title,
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
