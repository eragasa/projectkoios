# Creating reading notes from a transcript

A transcript preserves what the source says. A reading note explains what the author is doing in a particular section and what a reader can take from it. Keep the two separate: a transcript correction belongs in a separately retained reviewed version, while an interpretation belongs in a reading note. The [Task plan](../tasks/pdf/creating-notes-from-transcript.md) describes the handoffs; it is not an execution engine.

## Choose the section and verify the source

1. Use the [book table of contents and source-numbered section records](create-transcript-from-pdf.md#hempel-vault-destinations) to select one chapter, section, or subsection. Identify the edition and the printed pages where the section starts and ends. Keep original printed, reprint, and PDF viewer page labels separate.
2. Read the retained transcript where it covers the selection. Compare headings, quotations, argument and equation labels, and any uncertain passages against the PDF. Read the PDF directly for pages outside the retained transcript; otherwise state which part of the section remains unread. Do not turn missing transcript coverage into a guessed passage.
3. Record the scope at the top of the note: the original pages read, the viewer pages for navigation, and what part of that range has a retained transcript. Identify the note as authored reading notes, not a complete transcription or an independent verification of the source's claims.

## Name and link the note

| Record | Vault name |
| --- | --- |
| Book table of contents | `citekey.00.md` |
| Section record | `citekey.xx.yy.md` |
| Reading note | `citekey_notes.xx.yy.zz.md` |
| Edition bibliography | `citekey.bib` |

In a reading-note filename, `xx` is the source chapter, `yy` the section, and `zz` the subsection. Use the actual source numbering and omit absent levels. For example, `Hempel1966_notes.02.02.md` covers §2.2; `Hempel1966.02.02.md` remains the section record. Printed argument labels such as `2a]` are locators within a note, not subsection numbers. Store the note alongside the book records in `projectkoios-notes/books/<citekey>/` and link it from its chapter and section record. Keep the original PDF and transcript in their existing private locations.

## Write the note

- Begin with the question the section addresses. Introduce definitions and assumptions before using them.
- Follow the printed order and preserve source numbering for examples, equations, and claims. For a result, separate the **claim**, **proof or derivation**, and **discussion**. Label notation changes and reconstructed derivations. If the book gives evidence or an example instead of a proof, call it that.
- Separate what the author says from the reader's inference, proposed use in a manuscript, or correction. Keep uncertainty visible rather than silently selecting a reading the source does not resolve.
- Cite each source-dependent passage with `[^citekey]` and a printed page or section locator. Give one entry per work under `## Bibliography` and link the shared edition `.bib`. A link to a scan is for navigation; cite the original printed page.

If using an LLM to draft, give it the reviewed passage, edition, printed locators, and allowed processing boundary. Ask it to distinguish source claims and reader inference, preserve printed labels, and mark missing evidence rather than fill it in. Compare the draft to the PDF before calling the note checked; a private transcript is not permission to send it to a service.

## Compose a semantic note in Python

[`ReadingNoteComposer`](../../python/src/projectkoios/docs/pdf/reading_note.py) binds an authored `SemanticDocument` draft to selected evidence from a `SemanticTranscript`. Supply the span IDs explicitly in transcript order. Select 1–256 spans from one transcript; chapter, section and subsection are represented by one to three integers from 1 to 99. The filename key permits ASCII letters, digits, `-` and `_`, starting with a letter or digit. For introductory material or appendices without this numeric structure, choose a different contract rather than assigning fictional numbers.

```python
from projectkoios.docs.pdf.reading_note import (
    ReadingNoteComposer,
    ReadingNoteRequest,
)
from projectkoios.docs.renderers.markdown import MarkdownDocumentRenderer

# draft: authored SemanticDocument, including any typed citations.
# transcript: retained SemanticTranscript for the edition.
# selected_span_ids: caller-selected exact IDs, in source order.
request = ReadingNoteRequest(
    citekey="Hempel1966",
    section_number=(2, 2),
    draft=draft,
    transcript=transcript,
    transcript_span_ids=selected_span_ids,
    reading_scope="original printed pp. 6–9",
    transcript_coverage="heading on printed p. 6 through p. 8",
)
result = ReadingNoteComposer().action(request=request)
assert result.filename == "Hempel1966_notes.02.02.md"
markdown = MarkdownDocumentRenderer().render(document=result.document)
```

The composer checks span membership and order, retains the transcript identity in the result, and adds a reading-scope section while preserving the authored draft sections. Scope descriptions are supplied by the reader, not verified by the software. Do not use a scope description to imply transcript evidence for a page read only in the PDF. Keep vault writing and navigation with the caller; the composer does not write files or emit an acceptance decision.

## Hempel pilot: note coverage is not transcript coverage

| Note | Printed pages read | Retained transcript used |
| --- | --- | --- |
| `Hempel1966_notes.02.01.md` — A case history as an example | 3–6 | End of §2.1 on p. 6. Earlier pages read directly from the scan. |
| `Hempel1966_notes.02.02.md` — Basic steps in testing a hypothesis | 6–9 | Heading on p. 6 through p. 8. The p. 9 examples were read directly from the scan. |

Before closing the task, check that the note links resolve, the cited locators are within the verified reading scope, and the PDF and retained transcript bytes still match their recorded hashes. The two notes cover their named sections; the transcript still covers printed pp. 6–8, and neither artifact covers all of Chapter 2.
