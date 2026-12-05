export class Repository {
  public readonly name: string;
  public readonly remoteUrl: string | null;

  public constructor({
    name,
    remoteUrl = null,
  }: Readonly<{
    name: string;
    remoteUrl?: string | null;
  }>) {
    this.name = name;
    this.remoteUrl = remoteUrl;
    Object.freeze(this);
  }
}

export class RepositoryWorktree {
  public readonly repository: Repository;
  public readonly root: string;

  public constructor({
    repository,
    root,
  }: Readonly<{
    repository: Repository;
    root: string;
  }>) {
    this.repository = repository;
    this.root = root;
    Object.freeze(this);
  }
}
