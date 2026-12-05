export class StrWireEnum {
    #value;
    constructor(value) {
        if (typeof value !== "string") {
            throw new TypeError("StrWireEnum member values must be strings");
        }
        this.#value = value;
    }
    toWire() {
        return this.#value;
    }
    static fromWire(wire) {
        if (typeof wire !== "string") {
            throw new TypeError("wire must be a string");
        }
        for (const member of this.members) {
            if (member.toWire() === wire) {
                return member;
            }
        }
        throw new Error(`unsupported ${this.name} wire label: ${wire}`);
    }
}
