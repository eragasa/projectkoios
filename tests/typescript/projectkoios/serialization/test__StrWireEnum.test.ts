import { describe, expect, it } from "vitest";
import { StrWireEnum } from "#projectkoios/serialization/enums.js";
import { BaseTypedRecord } from "#projectkoios/serialization/records.js";
import type { SerializableMapping } from "#projectkoios/serialization/typed_values.js";

class ExampleStrWireEnum extends StrWireEnum {
  public static readonly FIRST = new ExampleStrWireEnum("first");
  public static readonly SECOND = new ExampleStrWireEnum("second");
  public static readonly members = Object.freeze([
    ExampleStrWireEnum.FIRST,
    ExampleStrWireEnum.SECOND,
  ]);

  private constructor(value: unknown) {
    super(value);
    Object.freeze(this);
  }
}

class ExampleProbeRecord extends BaseTypedRecord {
  public readonly probe: ExampleStrWireEnum;

  public constructor(probe: ExampleStrWireEnum) {
    super();
    this.probe = probe;
    Object.freeze(this);
  }

  public static fromMapping(values: SerializableMapping): ExampleProbeRecord {
    if (Object.keys(values).length !== 1 || !("probe" in values)) {
      throw new Error("probe-record fields do not match");
    }
    const wire = values.probe;
    if (typeof wire !== "string") {
      throw new TypeError("probe must decode to a string");
    }
    return new ExampleProbeRecord(ExampleStrWireEnum.fromWire(wire));
  }

  protected mapping(): SerializableMapping {
    return { probe: this.probe.toWire() };
  }
}

describe("StrWireEnum", () => {
  it("round-trips exact string values", () => {
    for (const member of ExampleStrWireEnum.members) {
      const wire = member.toWire();

      expect(typeof wire).toBe("string");
      expect(ExampleStrWireEnum.fromWire(wire)).toBe(member);
    }
  });

  it("supports the common typed-record pipeline", () => {
    const record = new ExampleProbeRecord(ExampleStrWireEnum.SECOND);

    expect(record.toDict()).toEqual({ probe: "second" });
    expect(ExampleProbeRecord.fromDict(record.toDict()).probe).toBe(
      ExampleStrWireEnum.SECOND,
    );
    expect(ExampleProbeRecord.fromJson(record.toJson()).probe).toBe(
      ExampleStrWireEnum.SECOND,
    );
  });

  it("rejects wrong or unknown wire values", () => {
    expect(() => ExampleStrWireEnum.fromWire(true)).toThrow("string");
    expect(() => ExampleStrWireEnum.fromWire("unknown")).toThrow(
      "ExampleStrWireEnum",
    );
  });

  it("rejects non-string member values", () => {
    class InvalidStrWireEnum extends StrWireEnum {
      public constructor() {
        super(1);
      }
    }

    expect(() => new InvalidStrWireEnum()).toThrow("member values");
  });
});
