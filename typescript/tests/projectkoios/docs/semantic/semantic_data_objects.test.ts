import { describe, expect, it } from "vitest";
import { TaskSourceMaterial } from "#projectkoios/tasks/docs/index.js";
import {
  Bibliography,
  BibliographyEntry,
  BibliographyEntryField,
  BibliographyEntryType,
  BulletedList,
  Citation,
  CitationItem,
  CitationLocator,
  CodeBlock,
  Diagram,
  DiagramNotation,
  DisplayMath,
  DisplayMathEnvironment,
  DisplayMathRowNumbering,
  DocumentSection,
  DocumentSectionV2,
  InlineMath,
  MathNotation,
  NumberedList,
  Paragraph,
  Proof,
  SemanticDocument,
  SemanticDocumentV2,
  SemanticTranscript,
  SemanticTranscriptV2,
  SourceReference,
  Table,
  TableRow,
  TaggedDisplayMath,
  TaggedDisplayMathRow,
  Text,
  migrateDisplayMathV1ToV2,
} from "#projectkoios/docs/semantic/index.js";

const sourceIdentity = `source-document:sha256:${"2".repeat(64)}`;

function semanticFixture(): Readonly<{
  document: SemanticDocument;
  sourceReference: SourceReference;
}> {
  const sourceReference = new SourceReference({
    sourceIdentity,
    spanId: "span:introduction",
  });
  const inlineMath = new InlineMath({
    expression: "x^2",
    notation: MathNotation.LATEX,
    mathProfileId: "projectkoios.math.latex:v1",
    sourceReferences: [sourceReference],
  });
  const citation = new Citation({
    items: [
      new CitationItem({
        referenceId: "reference:one",
        locator: new CitationLocator({ kind: "page", value: "7" }),
        prefix: "see",
      }),
    ],
    sourceReferences: [sourceReference],
  });
  const paragraph = new Paragraph({
    content: [new Text({ value: "Semantic text " }), inlineMath, citation],
    sourceReferences: [sourceReference],
  });
  const bibliography = new Bibliography({
    entries: [
      new BibliographyEntry({
        id: "reference:one",
        citationKey: "Example2026",
        entryType: BibliographyEntryType.ARTICLE,
        fields: [
          new BibliographyEntryField({ name: "title", value: "Example" }),
          new BibliographyEntryField({ name: "year", value: "2026" }),
        ],
      }),
    ],
  });
  const displayMath = new DisplayMath({
    expression: "x = 1",
    notation: MathNotation.LATEX,
    mathProfileId: "projectkoios.math.latex:v1",
    label: "equation:one",
    sourceReferences: [sourceReference],
  });
  const section = new DocumentSection({
    id: "section:introduction",
    title: "Introduction",
    bibliography,
    content: [
      paragraph,
      displayMath,
      new Proof({
        id: "proof:one",
        title: "Proof",
        content: [paragraph, displayMath],
        sourceReferences: [sourceReference],
      }),
      new BulletedList({ items: [paragraph] }),
      new NumberedList({ items: [paragraph] }),
      new Table({
        columns: ["Claim", "Status"],
        rows: [new TableRow({ cells: ["Typed", "Verified"] })],
      }),
      new CodeBlock({ source: "const value = 1;", language: "typescript" }),
      new Diagram({
        source: "flowchart TD\nA --> B",
        notation: DiagramNotation.MERMAID,
      }),
      new DocumentSection({ id: "section:nested", title: "Nested" }),
    ],
    sourceReferences: [sourceReference],
  });
  return {
    document: new SemanticDocument({
      id: "document:semantic-example",
      title: "Semantic Example",
      sections: [section],
    }),
    sourceReference,
  };
}

describe("semantic document DataObjects", () => {
  it("constructs the closed semantic algebra as runtime-frozen values", () => {
    const { document } = semanticFixture();
    const section = document.sections[0];

    expect(document.profileId).toBe("projectkoios.docs.semantic-document:v1");
    expect(document.type).toBe("semantic_document");
    expect(
      section?.content.map((item) => ("type" in item ? item.type : null)),
    ).toEqual([
      "paragraph",
      "display_math",
      "proof",
      "bulleted_list",
      "numbered_list",
      "table",
      "code_block",
      "diagram",
      "document_section",
    ]);
    expect(Object.isFrozen(document)).toBe(true);
    expect(Object.isFrozen(document.sections)).toBe(true);
    expect(Object.isFrozen(section)).toBe(true);
    expect(Object.isFrozen(section?.content)).toBe(true);
    expect("render" in SemanticDocument.prototype).toBe(false);
    expect("fromMapping" in SemanticDocument).toBe(false);
  });

  it("copies supplied arrays before freezing represented state", () => {
    const paragraph = new Paragraph({ content: [new Text({ value: "One" })] });
    const content = [paragraph];
    const section = new DocumentSection({
      id: "section:copy",
      title: "Copy",
      content,
    });

    content.push(new Paragraph({ content: [new Text({ value: "Two" })] }));

    expect(section.content).toHaveLength(1);
    expect(Object.isFrozen(section.content)).toBe(true);
  });

  it("composes canonical Task DataObjects without duplicating them", () => {
    const source = new TaskSourceMaterial({
      sourceId: "requirements",
      role: "requirements_source",
      repositoryPath: "requirements.md",
      sha256: "0".repeat(64),
      byteCount: 1,
    });
    const section = new DocumentSection({
      id: "section:task",
      title: "Task",
      content: [source],
    });

    expect(section.content).toEqual([source]);
    expect(section.content[0]).toBe(source);
  });

  it("retains transcript provenance without implying final acceptance", () => {
    const { document, sourceReference } = semanticFixture();
    const transcript = new SemanticTranscript({
      id: document.id,
      title: document.title,
      sections: document.sections,
      sourceIdentity,
      transcriptIdentity: `transcript:sha256:${"3".repeat(64)}`,
      provenance: [sourceReference],
      sourceSpanIds: [sourceReference.spanId],
      complete: false,
      limitations: ["One source region was unavailable."],
    });

    expect(transcript).toBeInstanceOf(SemanticDocument);
    expect(transcript.profileId).toBe(
      "projectkoios.docs.semantic-transcript:v1",
    );
    expect(transcript.type).toBe("semantic_transcript");
    expect(Object.isFrozen(transcript.provenance)).toBe(true);
    expect(Object.isFrozen(transcript.limitations)).toBe(true);
  });

  it("rejects correlated table, citation, and transcript failures", () => {
    expect(
      () =>
        new Table({
          columns: ["one", "two"],
          rows: [new TableRow({ cells: ["one"] })],
        }),
    ).toThrow("column count");

    expect(
      () =>
        new Citation({
          items: [
            new CitationItem({ referenceId: "reference:one" }),
            new CitationItem({ referenceId: "reference:one" }),
          ],
        }),
    ).toThrow("unique");

    const { document, sourceReference } = semanticFixture();
    expect(
      () =>
        new SemanticTranscript({
          id: document.id,
          title: document.title,
          sections: document.sections,
          sourceIdentity,
          transcriptIdentity: "transcript:incomplete",
          provenance: [sourceReference],
          sourceSpanIds: [sourceReference.spanId],
          complete: false,
        }),
    ).toThrow("declare limitations");
  });

  it("provides immutable bibliography value operations", () => {
    const entry = new BibliographyEntry({
      id: "reference:one",
      citationKey: "Example2026",
      entryType: BibliographyEntryType.ARTICLE,
      fields: [new BibliographyEntryField({ name: "title", value: "Example" })],
    });
    const bibliography = new Bibliography().withEntry({ entry });

    expect(bibliography.entryById({ entryId: entry.id })).toBe(entry);
    expect(bibliography.entryByCitationKey(entry.citationKey)).toBe(entry);
    expect(bibliography.entriesByCitationKey()).toEqual({ Example2026: entry });
    expect([...bibliography]).toEqual(["Example2026"]);
    expect(Object.isFrozen(bibliography)).toBe(true);
  });

  it("constructs version-matched tagged display documents and transcripts", () => {
    const sourceReference = new SourceReference({
      sourceIdentity,
      spanId: "span:tagged-display",
    });
    const display = new TaggedDisplayMath({
      environment: DisplayMathEnvironment.ALIGN,
      rows: [
        new TaggedDisplayMathRow({
          expression: "a&=b",
          numbering: DisplayMathRowNumbering.TAGGED,
          visibleTag: "A.1",
          label: "eq:A.1",
        }),
        new TaggedDisplayMathRow({
          expression: "c&=d",
          numbering: DisplayMathRowNumbering.SUPPRESSED,
        }),
      ],
      notation: MathNotation.LATEX,
      mathProfileId: "projectkoios.math.latex:v1",
      sourceReferences: [sourceReference],
    });
    const section = new DocumentSectionV2({
      id: "section:v2",
      title: "Version two",
      content: [display],
    });
    const document = new SemanticDocumentV2({
      id: "document:v2",
      title: "Document v2",
      sections: [section],
    });
    const transcript = new SemanticTranscriptV2({
      id: "transcript:v2",
      title: "Transcript v2",
      sections: [section],
      sourceIdentity,
      transcriptIdentity: "transcript:sha256:v2",
      provenance: [sourceReference],
      sourceSpanIds: [sourceReference.spanId],
      complete: true,
    });

    expect(document.profileId).toBe("projectkoios.docs.semantic-document:v2");
    expect(transcript.profileId).toBe(
      "projectkoios.docs.semantic-transcript:v2",
    );
    expect(display.rows.map((row) => row.numbering)).toEqual([
      "tagged",
      "suppressed",
    ]);
    expect(
      () =>
        new SemanticDocumentV2({
          id: "mixed",
          title: "Mixed",
          sections: [
            new DocumentSection({ id: "v1", title: "V1" }),
          ] as unknown as DocumentSectionV2[],
        }),
    ).toThrow("DocumentSectionV2");
  });

  it("migrates only explicit single-row v1 equations", () => {
    const value = new DisplayMath({
      expression: "E=mc^2",
      notation: MathNotation.LATEX,
      mathProfileId: "projectkoios.math.latex:v1",
      label: "eq:energy",
    });
    const migrated = migrateDisplayMathV1ToV2({
      value,
      environment: DisplayMathEnvironment.EQUATION,
      visibleTag: "1.2",
    });

    expect(migrated.rows[0]).toMatchObject({
      expression: value.expression,
      visibleTag: "1.2",
      label: value.label,
    });
    expect(() =>
      migrateDisplayMathV1ToV2({
        value,
        environment: DisplayMathEnvironment.GATHER,
        visibleTag: "1.2",
      }),
    ).toThrow("only the equation");
  });
});
