import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";

export default defineConfig({
  resolve: {
    alias: {
      "#projectkoios": fileURLToPath(
        new URL("./src/typescript/projectkoios", import.meta.url),
      ),
    },
  },
  test: {
    environment: "node",
    include: ["tests/typescript/**/*.test.ts"],
    coverage: { enabled: false },
  },
});
