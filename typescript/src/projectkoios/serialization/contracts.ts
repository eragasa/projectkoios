export abstract class JsonSerializer<RecordT, WireT extends string | Uint8Array> {
  public abstract serialize(record: RecordT): WireT;
}

export abstract class JsonDeserializer<RecordT, WireT extends string | Uint8Array> {
  public abstract deserialize(wire: WireT): RecordT;
}

export abstract class JsonCodec<
  RecordT,
  WireT extends string | Uint8Array,
> extends JsonSerializer<RecordT, WireT> {
  public abstract deserialize(wire: WireT): RecordT;
}
