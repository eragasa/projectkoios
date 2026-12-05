export declare abstract class JsonSerializer<RecordT, WireT extends string | Uint8Array> {
    abstract serialize(record: RecordT): WireT;
}
export declare abstract class JsonDeserializer<RecordT, WireT extends string | Uint8Array> {
    abstract deserialize(wire: WireT): RecordT;
}
export declare abstract class JsonCodec<RecordT, WireT extends string | Uint8Array> extends JsonSerializer<RecordT, WireT> {
    abstract deserialize(wire: WireT): RecordT;
}
