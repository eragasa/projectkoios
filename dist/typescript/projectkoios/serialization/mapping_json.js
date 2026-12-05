import { JsonDeserializer, JsonSerializer, } from "./contracts.js";
import { TypedJsonValueCodec, } from "./typed_values.js";
export class TypedJsonMappingSerializer extends JsonSerializer {
    #codec = new TypedJsonValueCodec();
    serialize(record) {
        if (!this.isMapping(record)) {
            throw new TypeError("record must be a mapping");
        }
        return this.#codec.serializeBytes(record);
    }
    isMapping(value) {
        return typeof value === "object" && value !== null && !Array.isArray(value);
    }
}
export class TypedJsonMappingDeserializer extends JsonDeserializer {
    #codec = new TypedJsonValueCodec();
    deserialize(wire) {
        const values = this.#codec.deserializeBytes(wire);
        if (!this.isMapping(values)) {
            throw new TypeError("JSON bytes must decode to a mapping");
        }
        return values;
    }
    isMapping(value) {
        return typeof value === "object" && value !== null && !Array.isArray(value);
    }
}
