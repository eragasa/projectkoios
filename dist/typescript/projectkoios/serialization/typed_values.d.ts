export type JsonScalar = null | boolean | number | string;
export interface JsonMapping {
    readonly [key: string]: JsonValue;
}
export type JsonValue = JsonScalar | readonly JsonValue[] | JsonMapping;
export interface DictionaryRecord {
    toDict(): SerializableMapping;
}
export interface SerializableMapping {
    readonly [key: string]: SerializableValue;
}
export type SerializableValue = JsonScalar | DictionaryRecord | readonly SerializableValue[] | SerializableMapping;
export declare class TypedJsonValueCodec {
    serializeBytes(value: SerializableValue): Uint8Array;
    deserializeBytes(wire: Uint8Array): SerializableValue;
    serialize(value: SerializableValue): JsonValue;
    deserialize(value: JsonValue): SerializableValue;
    private rejectDuplicateMembers;
    private jsonValue;
    private isSerializableArray;
    private isJsonArray;
    private isUnknownArray;
    private isJsonMapping;
    private isDictionaryRecord;
    private isMapping;
    private isUnknownMapping;
}
