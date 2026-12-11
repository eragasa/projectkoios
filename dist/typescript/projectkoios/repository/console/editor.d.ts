export declare class RepositoryTaskEditorDocument {
    readonly sourcePath: string;
    readonly sourceSha256: string;
    readonly sourceText: string;
    readonly transcript: Readonly<Record<string, unknown>>;
    constructor(values: Readonly<{
        sourcePath: string;
        sourceSha256: string;
        sourceText: string;
        transcript: Readonly<Record<string, unknown>>;
    }>);
}
export declare class RepositoryTaskEditor {
    #private;
    constructor(values?: Readonly<{
        baseUrl?: string;
    }>);
    listDocuments(): Promise<readonly string[]>;
    readDocument(values: Readonly<{
        sourcePath: string;
    }>): Promise<RepositoryTaskEditorDocument>;
    previewDocument(values: Readonly<{
        sourcePath: string;
        sourceText: string;
    }>): Promise<RepositoryTaskEditorDocument>;
    saveDocument(values: Readonly<{
        sourcePath: string;
        sourceText: string;
        expectedSha256: string;
    }>): Promise<RepositoryTaskEditorDocument>;
}
export declare function mountRepositoryTaskConsole(container: HTMLElement, editor?: RepositoryTaskEditor): Promise<void>;
