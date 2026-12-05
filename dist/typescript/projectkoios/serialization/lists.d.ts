export declare class DataList<ItemT> implements Iterable<ItemT> {
    readonly items: readonly ItemT[];
    constructor({ items }: Readonly<{
        items: readonly ItemT[];
    }>);
    get length(): number;
    at(index: number): ItemT | undefined;
    slice(start?: number, end?: number): readonly ItemT[];
    [Symbol.iterator](): Iterator<ItemT>;
}
