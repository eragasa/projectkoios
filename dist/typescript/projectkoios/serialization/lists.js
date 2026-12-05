export class DataList {
    items;
    constructor({ items }) {
        const candidate = items;
        if (!Array.isArray(candidate)) {
            throw new TypeError("data list items must be an array");
        }
        this.items = Object.freeze([...items]);
        Object.freeze(this);
    }
    get length() {
        return this.items.length;
    }
    at(index) {
        return this.items.at(index);
    }
    slice(start, end) {
        return Object.freeze(this.items.slice(start, end));
    }
    [Symbol.iterator]() {
        return this.items[Symbol.iterator]();
    }
}
