import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";

export default defineConfig({
  resolve: {
    alias: {
      "#projectkoios": fileURLToPath(
        new URL("./typescript/src/projectkoios", import.meta.url),
      ),
    },
  },
  test: {
    environment: "node",
    include: ["typescript/tests/**/*.test.ts"],
    coverage: { enabled: false },
  },
});
