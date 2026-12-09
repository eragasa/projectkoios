import {
  JsonDeserializer,
  JsonSerializer,
} from "./contracts.js";
import {
  type SerializableMapping,
  TypedJsonValueCodec,
} from "./typed_values.js";

export class TypedJsonMappingSerializer extends JsonSerializer<
  SerializableMapping,
  Uint8Array
> {
  readonly #codec = new TypedJsonValueCodec();

  public serialize(record: SerializableMapping): Uint8Array {
    if (!this.isMapping(record)) {
      throw new TypeError("record must be a mapping");
    }
    return this.#codec.serializeBytes(record);
  }

  private isMapping(value: unknown): value is SerializableMapping {
    return typeof value === "object" && value !== null && !Array.isArray(value);
  }
}

export class TypedJsonMappingDeserializer extends JsonDeserializer<
  SerializableMapping,
  Uint8Array
> {
  readonly #codec = new TypedJsonValueCodec();

  public deserialize(wire: Uint8Array): SerializableMapping {
    const values = this.#codec.deserializeBytes(wire);
    if (!this.isMapping(values)) {
      throw new TypeError("JSON bytes must decode to a mapping");
    }
    return values;
  }

  private isMapping(value: unknown): value is SerializableMapping {
    return typeof value === "object" && value !== null && !Array.isArray(value);
  }
}
