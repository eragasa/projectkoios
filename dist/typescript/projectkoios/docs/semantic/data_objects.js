import { DevelopmentTask, TaskDecompositionEdge, TaskDependencyEdge, TaskSourceMaterial, } from "#projectkoios/tasks/docs/index.js";
function isExactInstance(value, owner) {
    return typeof value === "object"
        && value !== null
        && Object.getPrototypeOf(value) === owner.prototype;
}
function requireText(value, name, maximum) {
    if (typeof value !== "string" || value.trim().length === 0) {
        throw new TypeError(`${name} must be nonempty text`);
    }
    if (value.length > maximum) {
        throw new Error(`${name} exceeds ${maximum} characters`);
    }
    return value;
}
function requireOptionalText(value, name, maximum) {
    if (value === null)
        return null;
    return requireText(value, name, maximum);
}
function freezeArray(values, name, maximum, allowEmpty = true) {
    const candidate = values;
    if (!Array.isArray(candidate)) {
        throw new TypeError(`${name} must be an array`);
    }
    if (!allowEmpty && candidate.length === 0) {
        throw new Error(`${name} must not be empty`);
    }
    if (candidate.length > maximum) {
        throw new Error(`${name} exceeds ${maximum} items`);
    }
    return Object.freeze([...values]);
}
function requireExactItems(values, owners, message) {
    if (!values.every((value) => owners.some((owner) => isExactInstance(value, owner)))) {
        throw new TypeError(message);
    }
}
export class Text {
    static JSON_TYPE = "text";
    type = Text.JSON_TYPE;
    value;
    constructor({ value }) {
        this.value = requireText(value, "value", 1_000_000);
        Object.freeze(this);
    }
}
export class SourceReference {
    static JSON_TYPE = "source_reference";
    type = SourceReference.JSON_TYPE;
    sourceIdentity;
    spanId;
    constructor({ sourceIdentity, spanId, }) {
        this.sourceIdentity = requireText(sourceIdentity, "source_identity", 512);
        this.spanId = requireText(spanId, "span_id", 512);
        Object.freeze(this);
    }
}
export const MathNotation = Object.freeze({
    LATEX: "latex",
});
export class InlineMath {
    static JSON_TYPE = "inline_math";
    type = InlineMath.JSON_TYPE;
    expression;
    notation;
    mathProfileId;
    sourceReferences;
    constructor({ expression, notation, mathProfileId, sourceReferences = [], }) {
        this.expression = requireText(expression, "expression", 65_536);
        if (notation !== MathNotation.LATEX) {
            throw new TypeError("notation must be a MathNotation");
        }
        this.notation = notation;
        this.mathProfileId = requireText(mathProfileId, "math_profile_id", 512);
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export class CitationLocator {
    static JSON_TYPE = "citation_locator";
    type = CitationLocator.JSON_TYPE;
    kind;
    value;
    constructor({ kind, value }) {
        this.kind = requireText(kind, "kind", 64);
        this.value = requireText(value, "value", 512);
        Object.freeze(this);
    }
}
export class CitationItem {
    static JSON_TYPE = "citation_item";
    type = CitationItem.JSON_TYPE;
    referenceId;
    locator;
    prefix;
    suffix;
    constructor({ referenceId, locator = null, prefix = null, suffix = null, }) {
        this.referenceId = requireText(referenceId, "reference_id", 512);
        if (locator !== null && !isExactInstance(locator, CitationLocator)) {
            throw new TypeError("locator must be CitationLocator or null");
        }
        this.locator = locator;
        this.prefix = requireOptionalText(prefix, "prefix", 1024);
        this.suffix = requireOptionalText(suffix, "suffix", 1024);
        Object.freeze(this);
    }
}
export class Citation {
    static JSON_TYPE = "citation";
    type = Citation.JSON_TYPE;
    items;
    sourceReferences;
    constructor({ items, sourceReferences = [], }) {
        this.items = freezeArray(items, "items", 128, false);
        requireExactItems(this.items, [CitationItem], "items must contain CitationItem values");
        const referenceIds = this.items.map((item) => item.referenceId);
        if (new Set(referenceIds).size !== referenceIds.length) {
            throw new Error("citation reference identities must be unique");
        }
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export const BibliographyEntryType = Object.freeze({
    ARTICLE: "article",
    ARTWORK: "artwork",
    AUDIO: "audio",
    BIBNOTE: "bibnote",
    BOOK: "book",
    BOOKINBOOK: "bookinbook",
    BOOKLET: "booklet",
    COLLECTION: "collection",
    COMMENTARY: "commentary",
    CONFERENCE: "conference",
    CUSTOM_A: "customa",
    CUSTOM_B: "customb",
    CUSTOM_C: "customc",
    CUSTOM_D: "customd",
    CUSTOM_E: "custome",
    CUSTOM_F: "customf",
    DATASET: "dataset",
    IMAGE: "image",
    INBOOK: "inbook",
    INCOLLECTION: "incollection",
    INPROCEEDINGS: "inproceedings",
    INREFERENCE: "inreference",
    JURISDICTION: "jurisdiction",
    LEGAL: "legal",
    LEGISLATION: "legislation",
    LETTER: "letter",
    MANUAL: "manual",
    MASTERSTHESIS: "mastersthesis",
    MISC: "misc",
    MOVIE: "movie",
    MUSIC: "music",
    MVBOOK: "mvbook",
    MVCOLLECTION: "mvcollection",
    MVPROCEEDINGS: "mvproceedings",
    MVREFERENCE: "mvreference",
    ONLINE: "online",
    PATENT: "patent",
    PERFORMANCE: "performance",
    PERIODICAL: "periodical",
    PHDTHESIS: "phdthesis",
    PROCEEDINGS: "proceedings",
    REFERENCE: "reference",
    REPORT: "report",
    REVIEW: "review",
    SET: "set",
    SOFTWARE: "software",
    STANDARD: "standard",
    SUPPBOOK: "suppbook",
    SUPPCOLLECTION: "suppcollection",
    SUPPPERIODICAL: "suppperiodical",
    TECHREPORT: "techreport",
    THESIS: "thesis",
    UNPUBLISHED: "unpublished",
    VIDEO: "video",
    XDATA: "xdata",
});
const bibliographyEntryTypes = new Set(Object.values(BibliographyEntryType));
export class BibliographyEntryField {
    static JSON_TYPE = "bibliography_field";
    type = BibliographyEntryField.JSON_TYPE;
    name;
    value;
    constructor({ name, value }) {
        if (typeof name !== "string" || !/^[a-z][a-z0-9_-]*$/.test(name)) {
            throw new Error("bibliography field name is invalid");
        }
        if (name.length > 128) {
            throw new Error("bibliography field name exceeds 128 characters");
        }
        this.name = name;
        this.value = requireText(value, "value", 1_000_000);
        Object.freeze(this);
    }
}
export class BibliographyEntry {
    static JSON_TYPE = "bibliography_entry";
    type = BibliographyEntry.JSON_TYPE;
    id;
    citationKey;
    entryType;
    fields;
    constructor({ id, citationKey, entryType, fields, }) {
        this.id = requireText(id, "id", 512);
        if (typeof citationKey !== "string" || !/^[^\s,{}()=]+$/.test(citationKey)) {
            throw new Error("citation_key is invalid");
        }
        if (citationKey.length > 512) {
            throw new Error("citation_key exceeds 512 characters");
        }
        this.citationKey = citationKey;
        if (!bibliographyEntryTypes.has(entryType)) {
            throw new TypeError("entry_type must be a BibliographyEntryType");
        }
        this.entryType = entryType;
        this.fields = freezeArray(fields, "fields", 4096, false);
        requireExactItems(this.fields, [BibliographyEntryField], "fields must contain BibliographyEntryField values");
        const names = this.fields.map((field) => field.name);
        if (new Set(names).size !== names.length) {
            throw new Error("bibliography field names must be unique");
        }
        Object.freeze(this);
    }
    fieldsByName() {
        return Object.freeze(Object.fromEntries(this.fields.map((field) => [field.name, field])));
    }
}
export class Bibliography {
    static JSON_TYPE = "bibliography";
    type = Bibliography.JSON_TYPE;
    entries;
    constructor({ entries = [], } = {}) {
        this.entries = freezeArray(entries, "entries", 100_000);
        requireExactItems(this.entries, [BibliographyEntry], "entries must contain BibliographyEntry values");
        const ids = this.entries.map((entry) => entry.id);
        const citationKeys = this.entries.map((entry) => entry.citationKey);
        if (new Set(ids).size !== ids.length) {
            throw new Error("bibliography entry ids must be unique");
        }
        if (new Set(citationKeys).size !== citationKeys.length) {
            throw new Error("bibliography citation keys must be unique");
        }
        Object.freeze(this);
    }
    get length() {
        return this.entries.length;
    }
    withEntry({ entry }) {
        if (!isExactInstance(entry, BibliographyEntry)) {
            throw new TypeError("entry must be a BibliographyEntry");
        }
        return new Bibliography({ entries: [...this.entries, entry] });
    }
    entriesByCitationKey() {
        return Object.freeze(Object.fromEntries(this.entries.map((entry) => [entry.citationKey, entry])));
    }
    entryById({ entryId }) {
        const entry = this.entries.find((candidate) => candidate.id === entryId);
        if (entry === undefined)
            throw new Error(`unknown bibliography entry: ${entryId}`);
        return entry;
    }
    entryByCitationKey(citationKey) {
        const entry = this.entries.find((candidate) => candidate.citationKey === citationKey);
        if (entry === undefined) {
            throw new Error(`unknown bibliography citation key: ${citationKey}`);
        }
        return entry;
    }
    [Symbol.iterator]() {
        return this.entries.map((entry) => entry.citationKey)[Symbol.iterator]();
    }
}
export class CodeBlock {
    static JSON_TYPE = "code_block";
    type = CodeBlock.JSON_TYPE;
    source;
    language;
    constructor({ source, language = null, }) {
        if (typeof source !== "string" || source.length === 0) {
            throw new TypeError("source must be nonempty text");
        }
        if (source.length > 1_000_000) {
            throw new Error("source exceeds 1000000 characters");
        }
        if (language !== null
            && (typeof language !== "string"
                || !/^[A-Za-z0-9][A-Za-z0-9_+.-]*$/.test(language)
                || language.length > 128)) {
            throw new Error("language must be a syntax name or null");
        }
        this.source = source;
        this.language = language;
        Object.freeze(this);
    }
}
export const DiagramNotation = Object.freeze({
    MERMAID: "mermaid",
});
export class Diagram {
    static JSON_TYPE = "diagram";
    type = Diagram.JSON_TYPE;
    source;
    notation;
    constructor({ source, notation, }) {
        this.source = requireText(source, "source", 1_000_000);
        if (notation !== DiagramNotation.MERMAID) {
            throw new TypeError("notation must be a DiagramNotation");
        }
        this.notation = notation;
        Object.freeze(this);
    }
}
export class DisplayMath {
    static JSON_TYPE = "display_math";
    type = DisplayMath.JSON_TYPE;
    expression;
    notation;
    mathProfileId;
    label;
    sourceReferences;
    constructor({ expression, notation, mathProfileId, label = null, sourceReferences = [], }) {
        this.expression = requireText(expression, "expression", 262_144);
        if (notation !== MathNotation.LATEX) {
            throw new TypeError("notation must be a MathNotation");
        }
        this.notation = notation;
        this.mathProfileId = requireText(mathProfileId, "math_profile_id", 512);
        this.label = requireOptionalText(label, "label", 512);
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export class Paragraph {
    static JSON_TYPE = "paragraph";
    type = Paragraph.JSON_TYPE;
    content;
    sourceReferences;
    constructor({ content, sourceReferences = [], }) {
        this.content = freezeArray(content, "content", 16_384, false);
        requireExactItems(this.content, [Text, InlineMath, Citation], "content must contain Text, InlineMath, or Citation values");
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export class Proof {
    static JSON_TYPE = "proof";
    type = Proof.JSON_TYPE;
    id;
    title;
    content;
    sourceReferences;
    constructor({ id, content, title = null, sourceReferences = [], }) {
        this.id = requireText(id, "id", 512);
        this.title = requireOptionalText(title, "title", 4096);
        this.content = freezeArray(content, "content", 16_384, false);
        requireExactItems(this.content, [Paragraph, DisplayMath], "proof content must contain Paragraph or DisplayMath values");
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export class BulletedList {
    static JSON_TYPE = "bulleted_list";
    type = BulletedList.JSON_TYPE;
    items;
    constructor({ items }) {
        this.items = freezeArray(items, "items", 4096, false);
        requireExactItems(this.items, [Paragraph], "items must contain Paragraph values");
        Object.freeze(this);
    }
}
export class NumberedList {
    static JSON_TYPE = "numbered_list";
    type = NumberedList.JSON_TYPE;
    items;
    constructor({ items }) {
        this.items = freezeArray(items, "items", 4096, false);
        requireExactItems(this.items, [Paragraph], "items must contain Paragraph values");
        Object.freeze(this);
    }
}
export class TableRow {
    static JSON_TYPE = "table_row";
    type = TableRow.JSON_TYPE;
    cells;
    constructor({ cells }) {
        const frozenCells = freezeArray(cells, "cells", 256);
        this.cells = Object.freeze(frozenCells.map((cell) => requireText(cell, "cell", 65_536)));
        Object.freeze(this);
    }
}
export class Table {
    static JSON_TYPE = "table";
    type = Table.JSON_TYPE;
    columns;
    rows;
    constructor({ columns, rows = [], }) {
        const frozenColumns = freezeArray(columns, "columns", 256, false);
        this.columns = Object.freeze(frozenColumns.map((column) => {
            const value = requireText(column, "column", 4096);
            if (value.includes("\n") || value.includes("\r")) {
                throw new Error("columns must be single-line text");
            }
            return value;
        }));
        if (new Set(this.columns).size !== this.columns.length) {
            throw new Error("columns must be unique");
        }
        this.rows = freezeArray(rows, "rows", 100_000);
        requireExactItems(this.rows, [TableRow], "rows must contain TableRow values");
        if (this.rows.some((row) => row.cells.length !== this.columns.length)) {
            throw new Error("every row must match the column count");
        }
        Object.freeze(this);
    }
}
export class DocumentSection {
    static JSON_TYPE = "document_section";
    type = DocumentSection.JSON_TYPE;
    id;
    title;
    bibliography;
    content;
    sourceReferences;
    constructor({ id, title, bibliography = null, content = [], sourceReferences = [], }) {
        this.id = requireText(id, "id", 512);
        this.title = requireText(title, "title", 4096);
        if (bibliography !== null && !isExactInstance(bibliography, Bibliography)) {
            throw new TypeError("bibliography must be a Bibliography or null");
        }
        this.bibliography = bibliography;
        this.content = freezeArray(content, "content", 16_384);
        requireExactItems(this.content, [
            Paragraph,
            DisplayMath,
            Proof,
            BulletedList,
            NumberedList,
            Table,
            CodeBlock,
            Diagram,
            DocumentSection,
            TaskSourceMaterial,
            DevelopmentTask,
            TaskDecompositionEdge,
            TaskDependencyEdge,
        ], "document section contains an unsupported value");
        this.sourceReferences = freezeArray(sourceReferences, "source_references", 256);
        requireExactItems(this.sourceReferences, [SourceReference], "source_references must contain SourceReference values");
        Object.freeze(this);
    }
}
export class SemanticDocument {
    static PROFILE_ID = "projectkoios.docs.semantic-document:v1";
    static JSON_TYPE = "semantic_document";
    id;
    title;
    sections;
    constructor({ id, title, sections }) {
        this.id = requireText(id, "id", 512);
        this.title = requireText(title, "title", 4096);
        this.sections = freezeArray(sections, "sections", 4096, false);
        requireExactItems(this.sections, [DocumentSection], "sections must contain DocumentSection values");
        if (new.target === SemanticDocument)
            Object.freeze(this);
    }
    get profileId() {
        return "projectkoios.docs.semantic-document:v1";
    }
    get type() {
        return "semantic_document";
    }
    static documentProfileId() {
        return SemanticDocument.PROFILE_ID;
    }
}
export class SemanticTranscript extends SemanticDocument {
    static PROFILE_ID = "projectkoios.docs.semantic-transcript:v1";
    static JSON_TYPE = "semantic_transcript";
    sourceIdentity;
    transcriptIdentity;
    provenance;
    sourceSpanIds;
    complete;
    limitations;
    constructor({ id, title, sections, sourceIdentity, transcriptIdentity, provenance, sourceSpanIds, complete, limitations = [], }) {
        super({ id, title, sections });
        this.sourceIdentity = requireText(sourceIdentity, "source_identity", 512);
        this.transcriptIdentity = requireText(transcriptIdentity, "transcript_identity", 512);
        if (this.sourceIdentity === this.transcriptIdentity) {
            throw new Error("source_identity and transcript_identity must differ");
        }
        this.provenance = freezeArray(provenance, "provenance", 1_000_000, false);
        requireExactItems(this.provenance, [SourceReference], "provenance must contain SourceReference values");
        if (this.provenance.some((reference) => reference.sourceIdentity !== this.sourceIdentity)) {
            throw new Error("provenance source identities must match source_identity");
        }
        const frozenSpanIds = freezeArray(sourceSpanIds, "source_span_ids", 1_000_000, false);
        this.sourceSpanIds = Object.freeze(frozenSpanIds.map((spanId) => requireText(spanId, "source_span_id", 512)));
        const expectedSpanIds = this.provenance.map((reference) => reference.spanId);
        if (this.sourceSpanIds.length !== expectedSpanIds.length
            || this.sourceSpanIds.some((spanId, index) => spanId !== expectedSpanIds[index])) {
            throw new Error("source_span_ids must exactly match ordered provenance span_id values");
        }
        if (new Set(this.sourceSpanIds).size !== this.sourceSpanIds.length) {
            throw new Error("source_span_ids must be unique");
        }
        if (typeof complete !== "boolean") {
            throw new TypeError("complete must be a boolean");
        }
        this.complete = complete;
        const frozenLimitations = freezeArray(limitations, "limitations", 4096);
        this.limitations = Object.freeze(frozenLimitations.map((limitation) => requireText(limitation, "limitation", 4096)));
        if (!this.complete && this.limitations.length === 0) {
            throw new Error("an incomplete semantic transcript must declare limitations");
        }
        Object.freeze(this);
    }
    get profileId() {
        return "projectkoios.docs.semantic-transcript:v1";
    }
    get type() {
        return "semantic_transcript";
    }
    static documentProfileId() {
        return SemanticTranscript.PROFILE_ID;
    }
}
