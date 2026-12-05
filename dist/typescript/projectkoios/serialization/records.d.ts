import type { SerializableMapping } from "./typed_values.js";
interface TypedRecordClass<RecordT extends BaseTypedRecord> {
    fromMapping(values: SerializableMapping): RecordT;
}
export declare abstract class BaseTypedRecord {
    protected abstract mapping(): SerializableMapping;
    static fromMapping(values: SerializableMapping): BaseTypedRecord;
    toDict(): SerializableMapping;
    static fromDict<RecordT extends BaseTypedRecord>(this: TypedRecordClass<RecordT>, values: unknown): RecordT;
    toJson(): Uint8Array;
    static fromJson<RecordT extends BaseTypedRecord>(this: TypedRecordClass<RecordT>, wire: Uint8Array): RecordT;
    private static isMapping;
}
export {};
