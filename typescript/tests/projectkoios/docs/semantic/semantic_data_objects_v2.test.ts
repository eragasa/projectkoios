import { describe, expect, it } from "vitest";
import {
  DisplayMath,
  DisplayMathEnvironment,
  DisplayMathRowNumbering,
  DocumentSection,
  DocumentSectionV2,
  MathNotation,
  ProofV2,
  SemanticDocumentV2,
  SemanticTranscriptV2,
  SourceReference,
  TaggedDisplayMath,
  TaggedDisplayMathRow,
  migrateDisplayMathV1ToV2,
} from "#projectkoios/docs/semantic/index.js";

const sourceIdentity = `source-document:sha256:${"2".repeat(64)}`;

describe("semantic document v2 DataObjects", () => {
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
    const proof = new ProofV2({
      id: "proof:v2",
      title: "Proof v2",
      content: [display],
      sourceReferences: [sourceReference],
    });
    const section = new DocumentSectionV2({
      id: "section:v2",
      title: "Version two",
      content: [display, proof],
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
    expect(proof.content).toEqual([display]);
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

  it("retains transcript provenance and completeness invariants", () => {
    const sourceReference = new SourceReference({
      sourceIdentity,
      spanId: "span:transcript",
    });
    const section = new DocumentSectionV2({
      id: "section:v2",
      title: "Version two",
    });

    expect(
      () =>
        new SemanticTranscriptV2({
          id: "transcript:incomplete",
          title: "Incomplete",
          sections: [section],
          sourceIdentity,
          transcriptIdentity: "transcript:sha256:incomplete",
          provenance: [sourceReference],
          sourceSpanIds: [sourceReference.spanId],
          complete: false,
        }),
    ).toThrow("declare limitations");
    expect(
      () =>
        new SemanticTranscriptV2({
          id: "transcript:mismatch",
          title: "Mismatch",
          sections: [section],
          sourceIdentity,
          transcriptIdentity: "transcript:sha256:mismatch",
          provenance: [
            new SourceReference({
              sourceIdentity: "source-document:other",
              spanId: "span:transcript",
            }),
          ],
          sourceSpanIds: [sourceReference.spanId],
          complete: true,
        }),
    ).toThrow("must match source_identity");
  });

  it("uses code-point bounds for version-two text", () => {
    const row = new TaggedDisplayMathRow({
      expression: "a=b",
      numbering: DisplayMathRowNumbering.TAGGED,
      visibleTag: "1",
    });
    const value = new TaggedDisplayMath({
      environment: DisplayMathEnvironment.GATHER,
      rows: [
        new TaggedDisplayMathRow({
          expression: "a=b",
          numbering: DisplayMathRowNumbering.SUPPRESSED,
        }),
        row,
      ],
      notation: MathNotation.LATEX,
      mathProfileId: "😀".repeat(512),
    });

    expect([...value.mathProfileId]).toHaveLength(512);
    expect(
      () =>
        new TaggedDisplayMath({
          environment: DisplayMathEnvironment.EQUATION,
          rows: [row],
          notation: MathNotation.LATEX,
          mathProfileId: "😀".repeat(513),
        }),
    ).toThrow("exceeds 512");
  });

  it("rejects unrepresented version-two row state", () => {
    expect(
      () =>
        new TaggedDisplayMathRow({
          expression: "a=b",
          numbering: DisplayMathRowNumbering.TAGGED,
        }),
    ).toThrow("must declare visible_tag");
    expect(
      () =>
        new TaggedDisplayMathRow({
          expression: "a=b",
          numbering: DisplayMathRowNumbering.SUPPRESSED,
          label: "eq:one",
        }),
    ).toThrow("must not declare");
    expect(
      () =>
        new ProofV2({
          id: "mixed-proof",
          content: [
            new DisplayMath({
              expression: "a=b",
              notation: MathNotation.LATEX,
              mathProfileId: "projectkoios.math.latex:v1",
            }),
          ] as unknown as TaggedDisplayMath[],
        }),
    ).toThrow("TaggedDisplayMath");
    expect(
      () =>
        new TaggedDisplayMath({
          environment: DisplayMathEnvironment.EQUATION,
          rows: [
            new TaggedDisplayMathRow({
              expression: "a=b",
              numbering: DisplayMathRowNumbering.SUPPRESSED,
            }),
            new TaggedDisplayMathRow({
              expression: "c=d",
              numbering: DisplayMathRowNumbering.SUPPRESSED,
            }),
          ],
          notation: MathNotation.LATEX,
          mathProfileId: "projectkoios.math.latex:v1",
        }),
    ).toThrow("exactly one tagged row");
    expect(
      () =>
        new TaggedDisplayMath({
          environment: DisplayMathEnvironment.EQUATION,
          rows: [
            new TaggedDisplayMathRow({
              expression: "a=b",
              numbering: DisplayMathRowNumbering.SUPPRESSED,
            }),
          ],
          notation: MathNotation.LATEX,
          mathProfileId: "projectkoios.math.latex:v1",
        }),
    ).toThrow("exactly one tagged row");
    for (const environment of [
      DisplayMathEnvironment.ALIGN,
      DisplayMathEnvironment.GATHER,
    ]) {
      expect(
        () =>
          new TaggedDisplayMath({
            environment,
            rows: [
              new TaggedDisplayMathRow({
                expression: "a=b",
                numbering: DisplayMathRowNumbering.SUPPRESSED,
              }),
            ],
            notation: MathNotation.LATEX,
            mathProfileId: "projectkoios.math.latex:v1",
          }),
      ).toThrow("at least one tagged row");
    }
  });

  it("migrates only explicit single-row v1 equations", () => {
    const sourceReference = new SourceReference({
      sourceIdentity,
      spanId: "span:migration",
    });
    const value = new DisplayMath({
      expression: "E=mc^2",
      notation: MathNotation.LATEX,
      mathProfileId: "projectkoios.math.latex:v1",
      label: "eq:energy",
      sourceReferences: [sourceReference],
    });
    const migrated = migrateDisplayMathV1ToV2({
      value,
      environment: DisplayMathEnvironment.EQUATION,
      visibleTag: "1.2",
    });

    expect(migrated.rows[0]).toMatchObject({
      expression: "E=mc^2",
      numbering: DisplayMathRowNumbering.TAGGED,
      visibleTag: "1.2",
      label: "eq:energy",
    });
    expect(migrated.notation).toBe(MathNotation.LATEX);
    expect(migrated.mathProfileId).toBe("projectkoios.math.latex:v1");
    expect(migrated.sourceReferences).toEqual([sourceReference]);
    expect(() =>
      migrateDisplayMathV1ToV2({
        value,
        environment: DisplayMathEnvironment.GATHER,
        visibleTag: "1.2",
      }),
    ).toThrow("only the equation");
    expect(() =>
      migrateDisplayMathV1ToV2({
        value: new DisplayMath({
          expression: "a=b",
          notation: MathNotation.LATEX,
          mathProfileId: "projectkoios.math.latex:v1",
          label: "unsafe label",
        }),
        environment: DisplayMathEnvironment.EQUATION,
        visibleTag: "1",
      }),
    ).toThrow("safe display identifier");
  });
});
