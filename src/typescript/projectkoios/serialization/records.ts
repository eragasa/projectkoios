import {
  TypedJsonMappingDeserializer,
  TypedJsonMappingSerializer,
} from "./mapping_json.js";
import type { SerializableMapping } from "./typed_values.js";

interface TypedRecordClass<RecordT extends BaseTypedRecord> {
  fromMapping(values: SerializableMapping): RecordT;
}

export abstract class BaseTypedRecord {
  protected abstract mapping(): SerializableMapping;

  public static fromMapping(values: SerializableMapping): BaseTypedRecord {
    void values;
    throw new Error("concrete records must implement fromMapping");
  }

  public toDict(): SerializableMapping {
    return this.mapping();
  }

  public static fromDict<RecordT extends BaseTypedRecord>(
    this: TypedRecordClass<RecordT>,
    values: unknown,
  ): RecordT {
    if (!BaseTypedRecord.isMapping(values)) {
      throw new TypeError("values must be a mapping");
    }
    return this.fromMapping(values);
  }

  public toJson(): Uint8Array {
    return new TypedJsonMappingSerializer().serialize(this.toDict());
  }

  public static fromJson<RecordT extends BaseTypedRecord>(
    this: TypedRecordClass<RecordT>,
    wire: Uint8Array,
  ): RecordT {
    const values = new TypedJsonMappingDeserializer().deserialize(wire);
    return this.fromMapping(values);
  }

  private static isMapping(value: unknown): value is SerializableMapping {
    return typeof value === "object" && value !== null && !Array.isArray(value);
  }
}
