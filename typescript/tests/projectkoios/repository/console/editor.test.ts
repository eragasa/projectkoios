import { readFile } from "node:fs/promises";
import { afterEach, describe, expect, it, vi } from "vitest";
import {
  RepositoryTaskEditor,
  RepositoryTaskEditorDocument,
} from "#projectkoios/repository/console/editor.js";

const transcript = {
  type: "semantic_transcript",
  title: "Review title",
  sections: [],
  limitations: ["Diagnostic only"],
};

function response(value: unknown, status = 200): Response {
  return new Response(JSON.stringify(value), {
    status,
    headers: { "content-type": "application/json" },
  });
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("RepositoryTaskEditor", () => {
  it("lists repository-owned task documents", async () => {
    const fetch = vi.fn(() => Promise.resolve(response({
      documents: ["specs/json/tasks/semantic-documents.json"],
    })));
    vi.stubGlobal("fetch", fetch);

    const documents = await new RepositoryTaskEditor().listDocuments();

    expect(documents).toEqual([
      "specs/json/tasks/semantic-documents.json",
    ]);
    expect(fetch).toHaveBeenCalledWith("/api/documents", expect.any(Object));
  });

  it("reads, previews, and saves editor documents", async () => {
    const wire = {
      source_path: "specs/json/tasks/semantic-documents.json",
      source_sha256: "a".repeat(64),
      source_text: "{}\n",
      transcript,
    };
    const fetch = vi.fn(() => Promise.resolve(response(wire)));
    vi.stubGlobal("fetch", fetch);
    const editor = new RepositoryTaskEditor({ baseUrl: "http://console.test" });

    const read = await editor.readDocument({ sourcePath: wire.source_path });
    const preview = await editor.previewDocument({
      sourcePath: wire.source_path,
      sourceText: wire.source_text,
    });
    const saved = await editor.saveDocument({
      sourcePath: wire.source_path,
      sourceText: wire.source_text,
      expectedSha256: wire.source_sha256,
    });

    for (const document of [read, preview, saved]) {
      expect(document).toBeInstanceOf(RepositoryTaskEditorDocument);
      expect(document.transcript).toEqual(transcript);
    }
    expect(fetch).toHaveBeenCalledTimes(3);
  });

  it("constructs browser review without raw HTML injection", async () => {
    const source = await readFile(
      "typescript/src/projectkoios/repository/console/editor.ts",
      "utf8",
    );

    expect(source).toContain("textContent");
    expect(source).not.toContain(".innerHTML");
    expect(source).not.toContain("insertAdjacentHTML");
    expect(source).not.toContain("dangerouslySetInnerHTML");
  });

  it("surfaces bounded service failures", async () => {
    vi.stubGlobal("fetch", vi.fn(() => Promise.resolve(
      response({ message: "candidate is invalid" }, 422),
    )));

    await expect(new RepositoryTaskEditor().previewDocument({
      sourcePath: "specs/json/tasks/semantic-documents.json",
      sourceText: "{}",
    })).rejects.toThrow("candidate is invalid");
  });
});
