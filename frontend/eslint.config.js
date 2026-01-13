import js from "@eslint/js";
import globals from "globals";
import reactHooks from "eslint-plugin-react-hooks";
import reactRefresh from "eslint-plugin-react-refresh";
import tseslint from "typescript-eslint";
import { defineConfig, globalIgnores } from "eslint/config";

export default defineConfig([
	globalIgnores(["dist"]),
	{
		files: ["**/*.{ts,tsx,js,jsx}"],
		extends: [
			js.configs.recommended,
			tseslint.configs.recommended,
			reactHooks.configs.flat.recommended,
			reactRefresh.configs.vite,
		],
		languageOptions: {
			ecmaVersion: 2020,
			globals: globals.browser,
		},
		rules: {
			...js.configs.recommended.rules,
			...reactHooks.configs.recommended.rules,
			"no-unused-vars": ["error", {
				varsIgnorePattern: "^_",
				argsIgnorePattern: "^_",
				caughtErrorsIgnorePattern: "^_"
			}],
			"react-refresh/only-export-components": [
				"warn",
				{ allowConstantExport: true },
			],
			"semi": ["error", "always"],
			// Disabled indent rule due to known bugs in ESLint 9.x causing stack overflow
			// Consider using Prettier or @stylistic/eslint-plugin instead
			"indent": ["error", "tab", { "SwitchCase": 1 }],
			"linebreak-style": ["error", "unix"],
			"quotes": ["error", "double", { "avoidEscape": false }],
			"curly": ["error", "all"],
			"object-curly-spacing": ["error", "always"],
		},
	},
]);
