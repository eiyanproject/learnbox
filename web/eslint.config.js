// eslint for the shared homelab CI: the recommended JavaScript and
// TypeScript rules. Types are checked by tsc (npm run typecheck).
import js from "@eslint/js";
import globals from "globals";
import tseslint from "typescript-eslint";

export default tseslint.config(
  { ignores: ["dist/", "node_modules/"] },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  { languageOptions: { globals: globals.browser } },
);
