import { DevelopmentTask, TaskDecompositionEdge, TaskDependencyEdge, TaskSourceMaterial } from "#projectkoios/tasks/docs/index.js";
export declare class Text {
    static readonly JSON_TYPE = "text";
    readonly type: "text";
    readonly value: string;
    constructor({ value }: Readonly<{
        value: string;
    }>);
}
export declare class SourceReference {
    static readonly JSON_TYPE = "source_reference";
    readonly type: "source_reference";
    readonly sourceIdentity: string;
    readonly spanId: string;
    constructor({ sourceIdentity, spanId, }: Readonly<{
        sourceIdentity: string;
        spanId: string;
    }>);
}
export declare const MathNotation: Readonly<{
    readonly LATEX: "latex";
}>;
export type MathNotation = (typeof MathNotation)[keyof typeof MathNotation];
export declare class InlineMath {
    static readonly JSON_TYPE = "inline_math";
    readonly type: "inline_math";
    readonly expression: string;
    readonly notation: MathNotation;
    readonly mathProfileId: string;
    readonly sourceReferences: readonly SourceReference[];
    constructor({ expression, notation, mathProfileId, sourceReferences, }: Readonly<{
        expression: string;
        notation: MathNotation;
        mathProfileId: string;
        sourceReferences?: readonly SourceReference[];
    }>);
}
export declare class CitationLocator {
    static readonly JSON_TYPE = "citation_locator";
    readonly type: "citation_locator";
    readonly kind: string;
    readonly value: string;
    constructor({ kind, value }: Readonly<{
        kind: string;
        value: string;
    }>);
}
export declare class CitationItem {
    static readonly JSON_TYPE = "citation_item";
    readonly type: "citation_item";
    readonly referenceId: string;
    readonly locator: CitationLocator | null;
    readonly prefix: string | null;
    readonly suffix: string | null;
    constructor({ referenceId, locator, prefix, suffix, }: Readonly<{
        referenceId: string;
        locator?: CitationLocator | null;
        prefix?: string | null;
        suffix?: string | null;
    }>);
}
export declare class Citation {
    static readonly JSON_TYPE = "citation";
    readonly type: "citation";
    readonly items: readonly CitationItem[];
    readonly sourceReferences: readonly SourceReference[];
    constructor({ items, sourceReferences, }: Readonly<{
        items: readonly CitationItem[];
        sourceReferences?: readonly SourceReference[];
    }>);
}
export declare const BibliographyEntryType: Readonly<{
    readonly ARTICLE: "article";
    readonly ARTWORK: "artwork";
    readonly AUDIO: "audio";
    readonly BIBNOTE: "bibnote";
    readonly BOOK: "book";
    readonly BOOKINBOOK: "bookinbook";
    readonly BOOKLET: "booklet";
    readonly COLLECTION: "collection";
    readonly COMMENTARY: "commentary";
    readonly CONFERENCE: "conference";
    readonly CUSTOM_A: "customa";
    readonly CUSTOM_B: "customb";
    readonly CUSTOM_C: "customc";
    readonly CUSTOM_D: "customd";
    readonly CUSTOM_E: "custome";
    readonly CUSTOM_F: "customf";
    readonly DATASET: "dataset";
    readonly IMAGE: "image";
    readonly INBOOK: "inbook";
    readonly INCOLLECTION: "incollection";
    readonly INPROCEEDINGS: "inproceedings";
    readonly INREFERENCE: "inreference";
    readonly JURISDICTION: "jurisdiction";
    readonly LEGAL: "legal";
    readonly LEGISLATION: "legislation";
    readonly LETTER: "letter";
    readonly MANUAL: "manual";
    readonly MASTERSTHESIS: "mastersthesis";
    readonly MISC: "misc";
    readonly MOVIE: "movie";
    readonly MUSIC: "music";
    readonly MVBOOK: "mvbook";
    readonly MVCOLLECTION: "mvcollection";
    readonly MVPROCEEDINGS: "mvproceedings";
    readonly MVREFERENCE: "mvreference";
    readonly ONLINE: "online";
    readonly PATENT: "patent";
    readonly PERFORMANCE: "performance";
    readonly PERIODICAL: "periodical";
    readonly PHDTHESIS: "phdthesis";
    readonly PROCEEDINGS: "proceedings";
    readonly REFERENCE: "reference";
    readonly REPORT: "report";
    readonly REVIEW: "review";
    readonly SET: "set";
    readonly SOFTWARE: "software";
    readonly STANDARD: "standard";
    readonly SUPPBOOK: "suppbook";
    readonly SUPPCOLLECTION: "suppcollection";
    readonly SUPPPERIODICAL: "suppperiodical";
    readonly TECHREPORT: "techreport";
    readonly THESIS: "thesis";
    readonly UNPUBLISHED: "unpublished";
    readonly VIDEO: "video";
    readonly XDATA: "xdata";
}>;
export type BibliographyEntryType = (typeof BibliographyEntryType)[keyof typeof BibliographyEntryType];
export declare class BibliographyEntryField {
    static readonly JSON_TYPE = "bibliography_field";
    readonly type: "bibliography_field";
    readonly name: string;
    readonly value: string;
    constructor({ name, value }: Readonly<{
        name: string;
        value: string;
    }>);
}
export declare class BibliographyEntry {
    static readonly JSON_TYPE = "bibliography_entry";
    readonly type: "bibliography_entry";
    readonly id: string;
    readonly citationKey: string;
    readonly entryType: BibliographyEntryType;
    readonly fields: readonly BibliographyEntryField[];
    constructor({ id, citationKey, entryType, fields, }: Readonly<{
        id: string;
        citationKey: string;
        entryType: BibliographyEntryType;
        fields: readonly BibliographyEntryField[];
    }>);
    fieldsByName(): Readonly<Record<string, BibliographyEntryField>>;
}
export declare class Bibliography implements Iterable<string> {
    static readonly JSON_TYPE = "bibliography";
    readonly type: "bibliography";
    readonly entries: readonly BibliographyEntry[];
    constructor({ entries, }?: Readonly<{
        entries?: readonly BibliographyEntry[];
    }>);
    get length(): number;
    withEntry({ entry }: Readonly<{
        entry: BibliographyEntry;
    }>): Bibliography;
    entriesByCitationKey(): Readonly<Record<string, BibliographyEntry>>;
    entryById({ entryId }: Readonly<{
        entryId: string;
    }>): BibliographyEntry;
    entryByCitationKey(citationKey: string): BibliographyEntry;
    [Symbol.iterator](): Iterator<string>;
}
export declare class CodeBlock {
    static readonly JSON_TYPE = "code_block";
    readonly type: "code_block";
    readonly source: string;
    readonly language: string | null;
    constructor({ source, language, }: Readonly<{
        source: string;
        language?: string | null;
    }>);
}
export declare const DiagramNotation: Readonly<{
    readonly MERMAID: "mermaid";
}>;
export type DiagramNotation = (typeof DiagramNotation)[keyof typeof DiagramNotation];
export declare class Diagram {
    static readonly JSON_TYPE = "diagram";
    readonly type: "diagram";
    readonly source: string;
    readonly notation: DiagramNotation;
    constructor({ source, notation, }: Readonly<{
        source: string;
        notation: DiagramNotation;
    }>);
}
export declare class DisplayMath {
    static readonly JSON_TYPE = "display_math";
    readonly type: "display_math";
    readonly expression: string;
    readonly notation: MathNotation;
    readonly mathProfileId: string;
    readonly label: string | null;
    readonly sourceReferences: readonly SourceReference[];
    constructor({ expression, notation, mathProfileId, label, sourceReferences, }: Readonly<{
        expression: string;
        notation: MathNotation;
        mathProfileId: string;
        label?: string | null;
        sourceReferences?: readonly SourceReference[];
    }>);
}
export type ParagraphContent = Text | InlineMath | Citation;
export declare class Paragraph {
    static readonly JSON_TYPE = "paragraph";
    readonly type: "paragraph";
    readonly content: readonly ParagraphContent[];
    readonly sourceReferences: readonly SourceReference[];
    constructor({ content, sourceReferences, }: Readonly<{
        content: readonly ParagraphContent[];
        sourceReferences?: readonly SourceReference[];
    }>);
}
export declare class Proof {
    static readonly JSON_TYPE = "proof";
    readonly type: "proof";
    readonly id: string;
    readonly title: string | null;
    readonly content: readonly (Paragraph | DisplayMath)[];
    readonly sourceReferences: readonly SourceReference[];
    constructor({ id, content, title, sourceReferences, }: Readonly<{
        id: string;
        content: readonly (Paragraph | DisplayMath)[];
        title?: string | null;
        sourceReferences?: readonly SourceReference[];
    }>);
}
export declare class BulletedList {
    static readonly JSON_TYPE = "bulleted_list";
    readonly type: "bulleted_list";
    readonly items: readonly Paragraph[];
    constructor({ items }: Readonly<{
        items: readonly Paragraph[];
    }>);
}
export declare class NumberedList {
    static readonly JSON_TYPE = "numbered_list";
    readonly type: "numbered_list";
    readonly items: readonly Paragraph[];
    constructor({ items }: Readonly<{
        items: readonly Paragraph[];
    }>);
}
export declare class TableRow {
    static readonly JSON_TYPE = "table_row";
    readonly type: "table_row";
    readonly cells: readonly string[];
    constructor({ cells }: Readonly<{
        cells: readonly string[];
    }>);
}
export declare class Table {
    static readonly JSON_TYPE = "table";
    readonly type: "table";
    readonly columns: readonly string[];
    readonly rows: readonly TableRow[];
    constructor({ columns, rows, }: Readonly<{
        columns: readonly string[];
        rows?: readonly TableRow[];
    }>);
}
export type DocumentSectionContent = Paragraph | DisplayMath | Proof | BulletedList | NumberedList | Table | CodeBlock | Diagram | DocumentSection | TaskSourceMaterial | DevelopmentTask | TaskDecompositionEdge | TaskDependencyEdge;
export declare class DocumentSection {
    static readonly JSON_TYPE = "document_section";
    readonly type: "document_section";
    readonly id: string;
    readonly title: string;
    readonly bibliography: Bibliography | null;
    readonly content: readonly DocumentSectionContent[];
    readonly sourceReferences: readonly SourceReference[];
    constructor({ id, title, bibliography, content, sourceReferences, }: Readonly<{
        id: string;
        title: string;
        bibliography?: Bibliography | null;
        content?: readonly DocumentSectionContent[];
        sourceReferences?: readonly SourceReference[];
    }>);
}
export interface SemanticDocumentValues {
    readonly id: string;
    readonly title: string;
    readonly sections: readonly DocumentSection[];
}
type SemanticProfileId = "projectkoios.docs.semantic-document:v1" | "projectkoios.docs.semantic-transcript:v1";
type SemanticDocumentType = "semantic_document" | "semantic_transcript";
export declare class SemanticDocument {
    static readonly PROFILE_ID: string;
    static readonly JSON_TYPE: string;
    readonly id: string;
    readonly title: string;
    readonly sections: readonly DocumentSection[];
    constructor({ id, title, sections }: SemanticDocumentValues);
    get profileId(): SemanticProfileId;
    get type(): SemanticDocumentType;
    static documentProfileId(): string;
}
export interface SemanticTranscriptValues extends SemanticDocumentValues {
    readonly sourceIdentity: string;
    readonly transcriptIdentity: string;
    readonly provenance: readonly SourceReference[];
    readonly sourceSpanIds: readonly string[];
    readonly complete: boolean;
    readonly limitations?: readonly string[];
}
export declare class SemanticTranscript extends SemanticDocument {
    static readonly PROFILE_ID = "projectkoios.docs.semantic-transcript:v1";
    static readonly JSON_TYPE = "semantic_transcript";
    readonly sourceIdentity: string;
    readonly transcriptIdentity: string;
    readonly provenance: readonly SourceReference[];
    readonly sourceSpanIds: readonly string[];
    readonly complete: boolean;
    readonly limitations: readonly string[];
    constructor({ id, title, sections, sourceIdentity, transcriptIdentity, provenance, sourceSpanIds, complete, limitations, }: SemanticTranscriptValues);
    get profileId(): "projectkoios.docs.semantic-transcript:v1";
    get type(): "semantic_transcript";
    static documentProfileId(): string;
}
export {};
