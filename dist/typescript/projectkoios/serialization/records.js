import { TypedJsonMappingDeserializer, TypedJsonMappingSerializer, } from "./mapping_json.js";
export class BaseTypedRecord {
    static fromMapping(values) {
        void values;
        throw new Error("concrete records must implement fromMapping");
    }
    toDict() {
        return this.mapping();
    }
    static fromDict(values) {
        if (!BaseTypedRecord.isMapping(values)) {
            throw new TypeError("values must be a mapping");
        }
        return this.fromMapping(values);
    }
    toJson() {
        return new TypedJsonMappingSerializer().serialize(this.toDict());
    }
    static fromJson(wire) {
        const values = new TypedJsonMappingDeserializer().deserialize(wire);
        return this.fromMapping(values);
    }
    static isMapping(value) {
        return typeof value === "object" && value !== null && !Array.isArray(value);
    }
}
