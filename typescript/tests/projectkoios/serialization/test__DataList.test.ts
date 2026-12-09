import { describe, expect, it } from "vitest";
import { DataList } from "#projectkoios/serialization/lists.js";

describe("DataList", () => {
  it("preserves order and sequence behavior", () => {
    const values = new DataList({ items: ["first", "second", "third"] });

    expect(values.length).toBe(3);
    expect([...values]).toEqual(["first", "second", "third"]);
    expect(values.at(1)).toBe("second");
    expect(values.slice(1)).toEqual(["second", "third"]);
    expect(Object.isFrozen(values.items)).toBe(true);
    expect(Object.isFrozen(values)).toBe(true);
  });

  it("requires an array", () => {
    expect(
      () => new DataList({ items: "value" as unknown as readonly string[] }),
    ).toThrow("array");
  });
});
