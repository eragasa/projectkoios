export abstract class StrWireEnum {
  readonly #value: string;

  protected constructor(value: unknown) {
    if (typeof value !== "string") {
      throw new TypeError("StrWireEnum member values must be strings");
    }
    this.#value = value;
  }

  public toWire(): string {
    return this.#value;
  }

  public static fromWire<MemberT extends StrWireEnum>(
    this: {
      readonly members: readonly MemberT[];
      readonly name: string;
    },
    wire: unknown,
  ): MemberT {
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
