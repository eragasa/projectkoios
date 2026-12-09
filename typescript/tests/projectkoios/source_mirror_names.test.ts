import { execFileSync } from "node:child_process";
import { describe, expect, it } from "vitest";

describe("TypeScript source-mirror names", () => {
  it("match authoritative Python modules, classes, and methods", () => {
    const output = execFileSync(
      process.execPath,
      ["tools/validate_typescript_source_mirrors.mjs"],
      { encoding: "utf8" },
    );

    expect(output.trim()).toBe("TypeScript source-mirror names are valid");
  });
});
