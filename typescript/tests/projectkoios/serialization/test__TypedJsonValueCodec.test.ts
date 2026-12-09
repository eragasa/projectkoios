import { describe, expect, it } from "vitest";
import {
  type SerializableMapping,
  TypedJsonValueCodec,
} from "#projectkoios/serialization/typed_values.js";

class UnsupportedValue {
  public readonly value = "value";
}

function isSerializableMapping(value: unknown): value is SerializableMapping {
  return (
    typeof value === "object"
    && value !== null
    && !Array.isArray(value)
    && !("toDict" in value)
  );
}

describe("TypedJsonValueCodec", () => {
  it("round-trips nested values and frozen tuple arrays", () => {
    const codec = new TypedJsonValueCodec();
    const represented: SerializableMapping = {
      enabled: true,
      labels: Object.freeze(["first", "second"]),
      nested: { count: 2, values: [1.5, null] },
    };

    const restored = codec.deserializeBytes(codec.serializeBytes(represented));

    expect(restored).toEqual(represented);
    expect(isSerializableMapping(restored)).toBe(true);
    if (!isSerializableMapping(restored)) {
      throw new Error("restored value must be a mapping");
    }
    expect(Object.isFrozen(restored.labels)).toBe(true);
  });

  it("produces canonical mapping order", () => {
    const codec = new TypedJsonValueCodec();

    expect(codec.serializeBytes({ b: 2, a: 1 })).toEqual(
      codec.serializeBytes({ a: 1, b: 2 }),
    );
  });

  it("rejects duplicate members and invalid JSON extensions", () => {
    const codec = new TypedJsonValueCodec();

    expect(() =>
      codec.deserializeBytes(
        new TextEncoder().encode('{"value": 1, "value": 2}\n'),
      ),
    ).toThrow("duplicate JSON object key");
    expect(() =>
      codec.deserializeBytes(new TextEncoder().encode('{"value": NaN}\n')),
    ).toThrow("strict JSON");
  });

  it("rejects reserved tags and unsupported objects", () => {
    const codec = new TypedJsonValueCodec();

    expect(() =>
      codec.serialize({ __projectkoios_type__: "caller value" }),
    ).toThrow("reserved");
    expect(() =>
      codec.serialize(new UnsupportedValue() as never),
    ).toThrow("unsupported serializable value");
  });

  it("rejects unknown typed JSON tags", () => {
    expect(() =>
      new TypedJsonValueCodec().deserialize({
        __projectkoios_type__: "unknown",
      }),
    ).toThrow("unknown typed JSON tag");
  });
});
