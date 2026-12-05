import tseslint from "typescript-eslint";

export default tseslint.config(
  {
    ignores: ["**/dist/**", "**/node_modules/**"],
  },
  ...tseslint.configs.recommendedTypeChecked,
  {
    files: ["src/typescript/**/*.ts", "tests/typescript/**/*.ts"],
    languageOptions: {
      parserOptions: {
        project: "./tsconfig.typescript.json",
        tsconfigRootDir: import.meta.dirname,
      },
    },
    rules: {
      "@typescript-eslint/consistent-type-imports": "error",
    },
  },
);
