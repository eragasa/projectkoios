export declare abstract class StrWireEnum {
    #private;
    protected constructor(value: unknown);
    toWire(): string;
    static fromWire<MemberT extends StrWireEnum>(this: {
        readonly members: readonly MemberT[];
        readonly name: string;
    }, wire: unknown): MemberT;
}
