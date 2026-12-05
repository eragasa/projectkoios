export class DataList<ItemT> implements Iterable<ItemT> {
  public readonly items: readonly ItemT[];

  public constructor({ items }: Readonly<{ items: readonly ItemT[] }>) {
    const candidate: unknown = items;
    if (!Array.isArray(candidate)) {
      throw new TypeError("data list items must be an array");
    }
    this.items = Object.freeze([...items]);
    Object.freeze(this);
  }

  public get length(): number {
    return this.items.length;
  }

  public at(index: number): ItemT | undefined {
    return this.items.at(index);
  }

  public slice(start?: number, end?: number): readonly ItemT[] {
    return Object.freeze(this.items.slice(start, end));
  }

  public [Symbol.iterator](): Iterator<ItemT> {
    return this.items[Symbol.iterator]();
  }
}
