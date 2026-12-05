import { JsonDeserializer, JsonSerializer } from "./contracts.js";
import { type SerializableMapping } from "./typed_values.js";
export declare class TypedJsonMappingSerializer extends JsonSerializer<SerializableMapping, Uint8Array> {
    #private;
    serialize(record: SerializableMapping): Uint8Array;
    private isMapping;
}
export declare class TypedJsonMappingDeserializer extends JsonDeserializer<SerializableMapping, Uint8Array> {
    #private;
    deserialize(wire: Uint8Array): SerializableMapping;
    private isMapping;
}
