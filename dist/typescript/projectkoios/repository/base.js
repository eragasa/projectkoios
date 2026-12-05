export class Repository {
    name;
    remoteUrl;
    constructor({ name, remoteUrl = null, }) {
        this.name = name;
        this.remoteUrl = remoteUrl;
        Object.freeze(this);
    }
}
export class RepositoryWorktree {
    repository;
    root;
    constructor({ repository, root, }) {
        this.repository = repository;
        this.root = root;
        Object.freeze(this);
    }
}
