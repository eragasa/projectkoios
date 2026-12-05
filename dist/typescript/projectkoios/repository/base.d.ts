export declare class Repository {
    readonly name: string;
    readonly remoteUrl: string | null;
    constructor({ name, remoteUrl, }: Readonly<{
        name: string;
        remoteUrl?: string | null;
    }>);
}
export declare class RepositoryWorktree {
    readonly repository: Repository;
    readonly root: string;
    constructor({ repository, root, }: Readonly<{
        repository: Repository;
        root: string;
    }>);
}
