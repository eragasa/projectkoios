export class RepositoryTaskEditorDocument {
    sourcePath;
    sourceSha256;
    sourceText;
    transcript;
    constructor(values) {
        if (typeof values.sourcePath !== "string" || values.sourcePath.length === 0) {
            throw new TypeError("sourcePath must be a nonempty string");
        }
        if (!/^[0-9a-f]{64}$/u.test(values.sourceSha256)) {
            throw new Error("sourceSha256 must be lowercase hexadecimal");
        }
        if (typeof values.sourceText !== "string") {
            throw new TypeError("sourceText must be a string");
        }
        if (typeof values.transcript !== "object"
            || values.transcript === null
            || Array.isArray(values.transcript)) {
            throw new TypeError("transcript must be a mapping");
        }
        this.sourcePath = values.sourcePath;
        this.sourceSha256 = values.sourceSha256;
        this.sourceText = values.sourceText;
        this.transcript = values.transcript;
        Object.freeze(this);
    }
}
export class RepositoryTaskEditor {
    #baseUrl;
    constructor(values = {}) {
        this.#baseUrl = values.baseUrl ?? "";
    }
    async listDocuments() {
        const wire = await this.#request("/api/documents");
        if (typeof wire !== "object"
            || wire === null
            || !("documents" in wire)
            || !Array.isArray(wire.documents)
            || !wire.documents.every((value) => typeof value === "string")) {
            throw new Error("document inventory response is invalid");
        }
        return Object.freeze([...wire.documents]);
    }
    async readDocument(values) {
        const query = new URLSearchParams({ path: values.sourcePath });
        return this.#document(await this.#request(`/api/document?${query.toString()}`));
    }
    async previewDocument(values) {
        return this.#document(await this.#request("/api/preview", {
            method: "POST",
            body: JSON.stringify({
                source_path: values.sourcePath,
                source_text: values.sourceText,
            }),
        }));
    }
    async saveDocument(values) {
        return this.#document(await this.#request("/api/document", {
            method: "PUT",
            body: JSON.stringify({
                source_path: values.sourcePath,
                source_text: values.sourceText,
                expected_sha256: values.expectedSha256,
            }),
        }));
    }
    #document(wire) {
        if (typeof wire !== "object"
            || wire === null
            || !("source_path" in wire)
            || !("source_sha256" in wire)
            || !("source_text" in wire)
            || !("transcript" in wire)
            || typeof wire.source_path !== "string"
            || typeof wire.source_sha256 !== "string"
            || typeof wire.source_text !== "string") {
            throw new Error("editor document response is invalid");
        }
        return new RepositoryTaskEditorDocument({
            sourcePath: wire.source_path,
            sourceSha256: wire.source_sha256,
            sourceText: wire.source_text,
            transcript: wire.transcript,
        });
    }
    async #request(path, init) {
        const response = await fetch(`${this.#baseUrl}${path}`, {
            ...init,
            headers: {
                "content-type": "application/json",
                ...init?.headers,
            },
        });
        const wire = await response.json();
        if (!response.ok) {
            if (typeof wire === "object"
                && wire !== null
                && "message" in wire
                && typeof wire.message === "string") {
                throw new Error(wire.message);
            }
            throw new Error(`repository console request failed: ${response.status}`);
        }
        return wire;
    }
}
function appendText(parent, tagName, text) {
    const element = document.createElement(tagName);
    element.textContent = text;
    parent.append(element);
    return element;
}
function labelFor(value) {
    if (typeof value === "string") {
        return value;
    }
    if (typeof value === "number" || typeof value === "boolean") {
        return String(value);
    }
    if (Array.isArray(value)) {
        return value.map(labelFor).filter((item) => item.length > 0).join(", ");
    }
    if (typeof value === "object" && value !== null) {
        return JSON.stringify(value) ?? "";
    }
    return "";
}
function renderRecord(parent, value) {
    if (typeof value !== "object" || value === null || Array.isArray(value)) {
        appendText(parent, "p", labelFor(value));
        return;
    }
    const record = value;
    if (record.type === "text" && typeof record.value === "string") {
        appendText(parent, "p", record.value);
        return;
    }
    if (record.type === "paragraph" && Array.isArray(record.content)) {
        for (const item of record.content) {
            renderRecord(parent, item);
        }
        return;
    }
    const card = document.createElement("article");
    card.className = "pk-card";
    const title = labelFor(record.title)
        || labelFor(record.task_id)
        || labelFor(record.source_id)
        || labelFor(record.parent_task_id)
        || labelFor(record.child_task_id)
        || labelFor(record.prerequisite_task_id)
        || labelFor(record.dependent_task_id)
        || labelFor(record.predecessor_task_id)
        || labelFor(record.type)
        || "Record";
    appendText(card, "h3", title);
    const omitted = new Set(["title", "type", "source_references"]);
    for (const [name, field] of Object.entries(record)) {
        if (omitted.has(name) || field === null || labelFor(field).length === 0) {
            continue;
        }
        const row = document.createElement("div");
        row.className = "pk-field";
        appendText(row, "strong", name.replaceAll("_", " "));
        appendText(row, "span", labelFor(field));
        card.append(row);
    }
    parent.append(card);
}
function renderTranscript(parent, transcript) {
    parent.replaceChildren();
    appendText(parent, "h1", labelFor(transcript.title));
    if (Array.isArray(transcript.limitations)) {
        for (const limitation of transcript.limitations) {
            const note = appendText(parent, "p", labelFor(limitation));
            note.className = "pk-limitation";
        }
    }
    const sections = transcript.sections;
    if (!Array.isArray(sections)) {
        return;
    }
    for (const rawSection of sections) {
        if (typeof rawSection !== "object"
            || rawSection === null
            || Array.isArray(rawSection)) {
            continue;
        }
        const section = rawSection;
        const panel = document.createElement("section");
        panel.className = "pk-section";
        appendText(panel, "h2", labelFor(section.title) || labelFor(section.id));
        if (Array.isArray(section.content)) {
            for (const record of section.content) {
                renderRecord(panel, record);
            }
        }
        parent.append(panel);
    }
}
export async function mountRepositoryTaskConsole(container, editor = new RepositoryTaskEditor()) {
    const shell = document.createElement("main");
    shell.className = "pk-console";
    const toolbar = document.createElement("div");
    toolbar.className = "pk-toolbar";
    const selector = document.createElement("select");
    const previewButton = document.createElement("button");
    previewButton.textContent = "Validate preview";
    const saveButton = document.createElement("button");
    saveButton.textContent = "Save JSON + Markdown";
    const status = document.createElement("span");
    status.className = "pk-status";
    toolbar.append(selector, previewButton, saveButton, status);
    const workspace = document.createElement("div");
    workspace.className = "pk-workspace";
    const sourcePane = document.createElement("div");
    sourcePane.className = "pk-source";
    const source = document.createElement("textarea");
    source.setAttribute("aria-label", "Tasks JSON source");
    source.spellcheck = false;
    sourcePane.append(source);
    const preview = document.createElement("div");
    preview.className = "pk-preview";
    workspace.append(sourcePane, preview);
    shell.append(toolbar, workspace);
    container.replaceChildren(shell);
    let authoritativeSha256 = "";
    let previewTimer;
    const setStatus = (message, error = false) => {
        status.textContent = message;
        status.dataset.error = String(error);
    };
    const show = async () => {
        if (selector.value.length === 0) {
            return;
        }
        try {
            setStatus("Loading…");
            const loaded = await editor.readDocument({ sourcePath: selector.value });
            source.value = loaded.sourceText;
            authoritativeSha256 = loaded.sourceSha256;
            renderTranscript(preview, loaded.transcript);
            setStatus("Validated");
        }
        catch (error) {
            setStatus(error instanceof Error ? error.message : String(error), true);
        }
    };
    const showPreview = async () => {
        try {
            setStatus("Validating…");
            const document = await editor.previewDocument({
                sourcePath: selector.value,
                sourceText: source.value,
            });
            renderTranscript(preview, document.transcript);
            setStatus("Preview valid");
        }
        catch (error) {
            setStatus(error instanceof Error ? error.message : String(error), true);
        }
    };
    selector.addEventListener("change", () => void show());
    previewButton.addEventListener("click", () => void showPreview());
    source.addEventListener("input", () => {
        clearTimeout(previewTimer);
        previewTimer = setTimeout(() => void showPreview(), 450);
    });
    saveButton.addEventListener("click", () => void (async () => {
        try {
            setStatus("Saving…");
            const saved = await editor.saveDocument({
                sourcePath: selector.value,
                sourceText: source.value,
                expectedSha256: authoritativeSha256,
            });
            authoritativeSha256 = saved.sourceSha256;
            renderTranscript(preview, saved.transcript);
            setStatus("Saved JSON and generated Markdown");
        }
        catch (error) {
            setStatus(error instanceof Error ? error.message : String(error), true);
        }
    })());
    try {
        const documents = await editor.listDocuments();
        for (const sourcePath of documents) {
            const option = document.createElement("option");
            option.value = sourcePath;
            option.textContent = sourcePath;
            selector.append(option);
        }
        await show();
    }
    catch (error) {
        setStatus(error instanceof Error ? error.message : String(error), true);
    }
}
