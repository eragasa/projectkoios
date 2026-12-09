import {
  DevelopmentTask,
  TaskDecompositionEdge,
  TaskDependencyEdge,
  TaskSourceMaterial,
} from "#projectkoios/tasks/docs/index.js";

interface RuntimeClass {
  readonly prototype: object;
}

function isExactInstance(value: unknown, owner: RuntimeClass): boolean {
  return typeof value === "object"
    && value !== null
    && Object.getPrototypeOf(value) === owner.prototype;
}

function requireText(value: unknown, name: string, maximum: number): string {
  if (typeof value !== "string" || value.trim().length === 0) {
    throw new TypeError(`${name} must be nonempty text`);
  }
  if (value.length > maximum) {
    throw new Error(`${name} exceeds ${maximum} characters`);
  }
  return value;
}

function requireOptionalText(
  value: unknown,
  name: string,
  maximum: number,
): string | null {
  if (value === null) return null;
  return requireText(value, name, maximum);
}

function freezeArray<ItemT>(
  values: readonly ItemT[],
  name: string,
  maximum: number,
  allowEmpty = true,
): readonly ItemT[] {
  const candidate: unknown = values;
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

function requireExactItems(
  values: readonly unknown[],
  owners: readonly RuntimeClass[],
  message: string,
): void {
  if (!values.every((value) => owners.some((owner) => isExactInstance(value, owner)))) {
    throw new TypeError(message);
  }
}

export class Text {
  public static readonly JSON_TYPE = "text";

  public readonly type: "text" = Text.JSON_TYPE;
  public readonly value: string;

  public constructor({ value }: Readonly<{ value: string }>) {
    this.value = requireText(value, "value", 1_000_000);
    Object.freeze(this);
  }
}

export class SourceReference {
  public static readonly JSON_TYPE = "source_reference";

  public readonly type: "source_reference" = SourceReference.JSON_TYPE;
  public readonly sourceIdentity: string;
  public readonly spanId: string;

  public constructor({
    sourceIdentity,
    spanId,
  }: Readonly<{ sourceIdentity: string; spanId: string }>) {
    this.sourceIdentity = requireText(sourceIdentity, "source_identity", 512);
    this.spanId = requireText(spanId, "span_id", 512);
    Object.freeze(this);
  }
}

export const MathNotation = Object.freeze({
  LATEX: "latex",
} as const);

export type MathNotation = (typeof MathNotation)[keyof typeof MathNotation];

export class InlineMath {
  public static readonly JSON_TYPE = "inline_math";

  public readonly type: "inline_math" = InlineMath.JSON_TYPE;
  public readonly expression: string;
  public readonly notation: MathNotation;
  public readonly mathProfileId: string;
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    expression,
    notation,
    mathProfileId,
    sourceReferences = [],
  }: Readonly<{
    expression: string;
    notation: MathNotation;
    mathProfileId: string;
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.expression = requireText(expression, "expression", 65_536);
    if (notation !== MathNotation.LATEX) {
      throw new TypeError("notation must be a MathNotation");
    }
    this.notation = notation;
    this.mathProfileId = requireText(mathProfileId, "math_profile_id", 512);
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
    Object.freeze(this);
  }
}

export class CitationLocator {
  public static readonly JSON_TYPE = "citation_locator";

  public readonly type: "citation_locator" = CitationLocator.JSON_TYPE;
  public readonly kind: string;
  public readonly value: string;

  public constructor({ kind, value }: Readonly<{ kind: string; value: string }>) {
    this.kind = requireText(kind, "kind", 64);
    this.value = requireText(value, "value", 512);
    Object.freeze(this);
  }
}

export class CitationItem {
  public static readonly JSON_TYPE = "citation_item";

  public readonly type: "citation_item" = CitationItem.JSON_TYPE;
  public readonly referenceId: string;
  public readonly locator: CitationLocator | null;
  public readonly prefix: string | null;
  public readonly suffix: string | null;

  public constructor({
    referenceId,
    locator = null,
    prefix = null,
    suffix = null,
  }: Readonly<{
    referenceId: string;
    locator?: CitationLocator | null;
    prefix?: string | null;
    suffix?: string | null;
  }>) {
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
  public static readonly JSON_TYPE = "citation";

  public readonly type: "citation" = Citation.JSON_TYPE;
  public readonly items: readonly CitationItem[];
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    items,
    sourceReferences = [],
  }: Readonly<{
    items: readonly CitationItem[];
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.items = freezeArray(items, "items", 128, false);
    requireExactItems(
      this.items,
      [CitationItem],
      "items must contain CitationItem values",
    );
    const referenceIds = this.items.map((item) => item.referenceId);
    if (new Set(referenceIds).size !== referenceIds.length) {
      throw new Error("citation reference identities must be unique");
    }
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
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
} as const);

export type BibliographyEntryType =
  (typeof BibliographyEntryType)[keyof typeof BibliographyEntryType];

const bibliographyEntryTypes = new Set<string>(
  Object.values(BibliographyEntryType),
);

export class BibliographyEntryField {
  public static readonly JSON_TYPE = "bibliography_field";

  public readonly type: "bibliography_field" = BibliographyEntryField.JSON_TYPE;
  public readonly name: string;
  public readonly value: string;

  public constructor({ name, value }: Readonly<{ name: string; value: string }>) {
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
  public static readonly JSON_TYPE = "bibliography_entry";

  public readonly type: "bibliography_entry" = BibliographyEntry.JSON_TYPE;
  public readonly id: string;
  public readonly citationKey: string;
  public readonly entryType: BibliographyEntryType;
  public readonly fields: readonly BibliographyEntryField[];

  public constructor({
    id,
    citationKey,
    entryType,
    fields,
  }: Readonly<{
    id: string;
    citationKey: string;
    entryType: BibliographyEntryType;
    fields: readonly BibliographyEntryField[];
  }>) {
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
    requireExactItems(
      this.fields,
      [BibliographyEntryField],
      "fields must contain BibliographyEntryField values",
    );
    const names = this.fields.map((field) => field.name);
    if (new Set(names).size !== names.length) {
      throw new Error("bibliography field names must be unique");
    }
    Object.freeze(this);
  }

  public fieldsByName(): Readonly<Record<string, BibliographyEntryField>> {
    return Object.freeze(Object.fromEntries(
      this.fields.map((field) => [field.name, field]),
    ));
  }
}

export class Bibliography implements Iterable<string> {
  public static readonly JSON_TYPE = "bibliography";

  public readonly type: "bibliography" = Bibliography.JSON_TYPE;
  public readonly entries: readonly BibliographyEntry[];

  public constructor({
    entries = [],
  }: Readonly<{ entries?: readonly BibliographyEntry[] }> = {}) {
    this.entries = freezeArray(entries, "entries", 100_000);
    requireExactItems(
      this.entries,
      [BibliographyEntry],
      "entries must contain BibliographyEntry values",
    );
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

  public get length(): number {
    return this.entries.length;
  }

  public withEntry({ entry }: Readonly<{ entry: BibliographyEntry }>): Bibliography {
    if (!isExactInstance(entry, BibliographyEntry)) {
      throw new TypeError("entry must be a BibliographyEntry");
    }
    return new Bibliography({ entries: [...this.entries, entry] });
  }

  public entriesByCitationKey(): Readonly<Record<string, BibliographyEntry>> {
    return Object.freeze(Object.fromEntries(
      this.entries.map((entry) => [entry.citationKey, entry]),
    ));
  }

  public entryById({ entryId }: Readonly<{ entryId: string }>): BibliographyEntry {
    const entry = this.entries.find((candidate) => candidate.id === entryId);
    if (entry === undefined) throw new Error(`unknown bibliography entry: ${entryId}`);
    return entry;
  }

  public entryByCitationKey(citationKey: string): BibliographyEntry {
    const entry = this.entries.find(
      (candidate) => candidate.citationKey === citationKey,
    );
    if (entry === undefined) {
      throw new Error(`unknown bibliography citation key: ${citationKey}`);
    }
    return entry;
  }

  public [Symbol.iterator](): Iterator<string> {
    return this.entries.map((entry) => entry.citationKey)[Symbol.iterator]();
  }
}

export class CodeBlock {
  public static readonly JSON_TYPE = "code_block";

  public readonly type: "code_block" = CodeBlock.JSON_TYPE;
  public readonly source: string;
  public readonly language: string | null;

  public constructor({
    source,
    language = null,
  }: Readonly<{ source: string; language?: string | null }>) {
    if (typeof source !== "string" || source.length === 0) {
      throw new TypeError("source must be nonempty text");
    }
    if (source.length > 1_000_000) {
      throw new Error("source exceeds 1000000 characters");
    }
    if (
      language !== null
      && (typeof language !== "string"
        || !/^[A-Za-z0-9][A-Za-z0-9_+.-]*$/.test(language)
        || language.length > 128)
    ) {
      throw new Error("language must be a syntax name or null");
    }
    this.source = source;
    this.language = language;
    Object.freeze(this);
  }
}

export const DiagramNotation = Object.freeze({
  MERMAID: "mermaid",
} as const);

export type DiagramNotation =
  (typeof DiagramNotation)[keyof typeof DiagramNotation];

export class Diagram {
  public static readonly JSON_TYPE = "diagram";

  public readonly type: "diagram" = Diagram.JSON_TYPE;
  public readonly source: string;
  public readonly notation: DiagramNotation;

  public constructor({
    source,
    notation,
  }: Readonly<{ source: string; notation: DiagramNotation }>) {
    this.source = requireText(source, "source", 1_000_000);
    if (notation !== DiagramNotation.MERMAID) {
      throw new TypeError("notation must be a DiagramNotation");
    }
    this.notation = notation;
    Object.freeze(this);
  }
}

export class DisplayMath {
  public static readonly JSON_TYPE = "display_math";

  public readonly type: "display_math" = DisplayMath.JSON_TYPE;
  public readonly expression: string;
  public readonly notation: MathNotation;
  public readonly mathProfileId: string;
  public readonly label: string | null;
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    expression,
    notation,
    mathProfileId,
    label = null,
    sourceReferences = [],
  }: Readonly<{
    expression: string;
    notation: MathNotation;
    mathProfileId: string;
    label?: string | null;
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.expression = requireText(expression, "expression", 262_144);
    if (notation !== MathNotation.LATEX) {
      throw new TypeError("notation must be a MathNotation");
    }
    this.notation = notation;
    this.mathProfileId = requireText(mathProfileId, "math_profile_id", 512);
    this.label = requireOptionalText(label, "label", 512);
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
    Object.freeze(this);
  }
}

export type ParagraphContent = Text | InlineMath | Citation;

export class Paragraph {
  public static readonly JSON_TYPE = "paragraph";

  public readonly type: "paragraph" = Paragraph.JSON_TYPE;
  public readonly content: readonly ParagraphContent[];
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    content,
    sourceReferences = [],
  }: Readonly<{
    content: readonly ParagraphContent[];
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.content = freezeArray(content, "content", 16_384, false);
    requireExactItems(
      this.content,
      [Text, InlineMath, Citation],
      "content must contain Text, InlineMath, or Citation values",
    );
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
    Object.freeze(this);
  }
}

export class Proof {
  public static readonly JSON_TYPE = "proof";

  public readonly type: "proof" = Proof.JSON_TYPE;
  public readonly id: string;
  public readonly title: string | null;
  public readonly content: readonly (Paragraph | DisplayMath)[];
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    id,
    content,
    title = null,
    sourceReferences = [],
  }: Readonly<{
    id: string;
    content: readonly (Paragraph | DisplayMath)[];
    title?: string | null;
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.id = requireText(id, "id", 512);
    this.title = requireOptionalText(title, "title", 4096);
    this.content = freezeArray(content, "content", 16_384, false);
    requireExactItems(
      this.content,
      [Paragraph, DisplayMath],
      "proof content must contain Paragraph or DisplayMath values",
    );
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
    Object.freeze(this);
  }
}

export class BulletedList {
  public static readonly JSON_TYPE = "bulleted_list";

  public readonly type: "bulleted_list" = BulletedList.JSON_TYPE;
  public readonly items: readonly Paragraph[];

  public constructor({ items }: Readonly<{ items: readonly Paragraph[] }>) {
    this.items = freezeArray(items, "items", 4096, false);
    requireExactItems(
      this.items,
      [Paragraph],
      "items must contain Paragraph values",
    );
    Object.freeze(this);
  }
}

export class NumberedList {
  public static readonly JSON_TYPE = "numbered_list";

  public readonly type: "numbered_list" = NumberedList.JSON_TYPE;
  public readonly items: readonly Paragraph[];

  public constructor({ items }: Readonly<{ items: readonly Paragraph[] }>) {
    this.items = freezeArray(items, "items", 4096, false);
    requireExactItems(
      this.items,
      [Paragraph],
      "items must contain Paragraph values",
    );
    Object.freeze(this);
  }
}

export class TableRow {
  public static readonly JSON_TYPE = "table_row";

  public readonly type: "table_row" = TableRow.JSON_TYPE;
  public readonly cells: readonly string[];

  public constructor({ cells }: Readonly<{ cells: readonly string[] }>) {
    const frozenCells = freezeArray(cells, "cells", 256);
    this.cells = Object.freeze(frozenCells.map((cell) =>
      requireText(cell, "cell", 65_536)));
    Object.freeze(this);
  }
}

export class Table {
  public static readonly JSON_TYPE = "table";

  public readonly type: "table" = Table.JSON_TYPE;
  public readonly columns: readonly string[];
  public readonly rows: readonly TableRow[];

  public constructor({
    columns,
    rows = [],
  }: Readonly<{ columns: readonly string[]; rows?: readonly TableRow[] }>) {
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

export type DocumentSectionContent =
  | Paragraph
  | DisplayMath
  | Proof
  | BulletedList
  | NumberedList
  | Table
  | CodeBlock
  | Diagram
  | DocumentSection
  | TaskSourceMaterial
  | DevelopmentTask
  | TaskDecompositionEdge
  | TaskDependencyEdge;

export class DocumentSection {
  public static readonly JSON_TYPE = "document_section";

  public readonly type: "document_section" = DocumentSection.JSON_TYPE;
  public readonly id: string;
  public readonly title: string;
  public readonly bibliography: Bibliography | null;
  public readonly content: readonly DocumentSectionContent[];
  public readonly sourceReferences: readonly SourceReference[];

  public constructor({
    id,
    title,
    bibliography = null,
    content = [],
    sourceReferences = [],
  }: Readonly<{
    id: string;
    title: string;
    bibliography?: Bibliography | null;
    content?: readonly DocumentSectionContent[];
    sourceReferences?: readonly SourceReference[];
  }>) {
    this.id = requireText(id, "id", 512);
    this.title = requireText(title, "title", 4096);
    if (bibliography !== null && !isExactInstance(bibliography, Bibliography)) {
      throw new TypeError("bibliography must be a Bibliography or null");
    }
    this.bibliography = bibliography;
    this.content = freezeArray(content, "content", 16_384);
    requireExactItems(
      this.content,
      [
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
      ],
      "document section contains an unsupported value",
    );
    this.sourceReferences = freezeArray(
      sourceReferences,
      "source_references",
      256,
    );
    requireExactItems(
      this.sourceReferences,
      [SourceReference],
      "source_references must contain SourceReference values",
    );
    Object.freeze(this);
  }
}

export interface SemanticDocumentValues {
  readonly id: string;
  readonly title: string;
  readonly sections: readonly DocumentSection[];
}

type SemanticProfileId =
  | "projectkoios.docs.semantic-document:v1"
  | "projectkoios.docs.semantic-transcript:v1";

type SemanticDocumentType = "semantic_document" | "semantic_transcript";

export class SemanticDocument {
  public static readonly PROFILE_ID: string =
    "projectkoios.docs.semantic-document:v1";
  public static readonly JSON_TYPE: string = "semantic_document";

  public readonly id: string;
  public readonly title: string;
  public readonly sections: readonly DocumentSection[];

  public constructor({ id, title, sections }: SemanticDocumentValues) {
    this.id = requireText(id, "id", 512);
    this.title = requireText(title, "title", 4096);
    this.sections = freezeArray(sections, "sections", 4096, false);
    requireExactItems(
      this.sections,
      [DocumentSection],
      "sections must contain DocumentSection values",
    );
    if (new.target === SemanticDocument) Object.freeze(this);
  }

  public get profileId(): SemanticProfileId {
    return "projectkoios.docs.semantic-document:v1";
  }

  public get type(): SemanticDocumentType {
    return "semantic_document";
  }

  public static documentProfileId(): string {
    return SemanticDocument.PROFILE_ID;
  }
}

export interface SemanticTranscriptValues extends SemanticDocumentValues {
  readonly sourceIdentity: string;
  readonly transcriptIdentity: string;
  readonly provenance: readonly SourceReference[];
  readonly sourceSpanIds: readonly string[];
  readonly complete: boolean;
  readonly limitations?: readonly string[];
}

export class SemanticTranscript extends SemanticDocument {
  public static readonly PROFILE_ID = "projectkoios.docs.semantic-transcript:v1";
  public static readonly JSON_TYPE = "semantic_transcript";

  public readonly sourceIdentity: string;
  public readonly transcriptIdentity: string;
  public readonly provenance: readonly SourceReference[];
  public readonly sourceSpanIds: readonly string[];
  public readonly complete: boolean;
  public readonly limitations: readonly string[];

  public constructor({
    id,
    title,
    sections,
    sourceIdentity,
    transcriptIdentity,
    provenance,
    sourceSpanIds,
    complete,
    limitations = [],
  }: SemanticTranscriptValues) {
    super({ id, title, sections });
    this.sourceIdentity = requireText(sourceIdentity, "source_identity", 512);
    this.transcriptIdentity = requireText(
      transcriptIdentity,
      "transcript_identity",
      512,
    );
    if (this.sourceIdentity === this.transcriptIdentity) {
      throw new Error("source_identity and transcript_identity must differ");
    }
    this.provenance = freezeArray(provenance, "provenance", 1_000_000, false);
    requireExactItems(
      this.provenance,
      [SourceReference],
      "provenance must contain SourceReference values",
    );
    if (
      this.provenance.some(
        (reference) => reference.sourceIdentity !== this.sourceIdentity,
      )
    ) {
      throw new Error("provenance source identities must match source_identity");
    }
    const frozenSpanIds = freezeArray(
      sourceSpanIds,
      "source_span_ids",
      1_000_000,
      false,
    );
    this.sourceSpanIds = Object.freeze(frozenSpanIds.map((spanId) =>
      requireText(spanId, "source_span_id", 512)));
    const expectedSpanIds = this.provenance.map((reference) => reference.spanId);
    if (
      this.sourceSpanIds.length !== expectedSpanIds.length
      || this.sourceSpanIds.some(
        (spanId, index) => spanId !== expectedSpanIds[index],
      )
    ) {
      throw new Error(
        "source_span_ids must exactly match ordered provenance span_id values",
      );
    }
    if (new Set(this.sourceSpanIds).size !== this.sourceSpanIds.length) {
      throw new Error("source_span_ids must be unique");
    }
    if (typeof complete !== "boolean") {
      throw new TypeError("complete must be a boolean");
    }
    this.complete = complete;
    const frozenLimitations = freezeArray(limitations, "limitations", 4096);
    this.limitations = Object.freeze(frozenLimitations.map((limitation) =>
      requireText(limitation, "limitation", 4096)));
    if (!this.complete && this.limitations.length === 0) {
      throw new Error(
        "an incomplete semantic transcript must declare limitations",
      );
    }
    Object.freeze(this);
  }

  public override get profileId(): "projectkoios.docs.semantic-transcript:v1" {
    return "projectkoios.docs.semantic-transcript:v1";
  }

  public override get type(): "semantic_transcript" {
    return "semantic_transcript";
  }

  public static override documentProfileId(): string {
    return SemanticTranscript.PROFILE_ID;
  }
}
