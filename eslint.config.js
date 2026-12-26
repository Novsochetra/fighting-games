import js from '@eslint/js';
import prettier from 'eslint-config-prettier';
import reactHooks from 'eslint-plugin-react-hooks';
import globals from 'globals';
import tseslint from 'typescript-eslint';
import { localRules } from './tools/eslint-rules/index.js';

const sizeAndComplexity = {
  complexity: ['error', 10],
  'max-depth': ['error', 3],
  'max-params': ['error', 4],
  'max-nested-callbacks': ['error', 3],
  'max-lines': ['error', { max: 150, skipBlankLines: true, skipComments: true }],
  'max-lines-per-function': ['error', { max: 40, skipBlankLines: true, skipComments: true }],
  'max-classes-per-file': ['error', 1],
};

const readability = {
  curly: ['error', 'all'],
  eqeqeq: ['error', 'always'],
  'id-length': ['error', { min: 2, properties: 'never', exceptions: ['x', 'y', 'i', 'j', '_'] }],
  'no-nested-ternary': 'error',
  'no-param-reassign': ['error', { props: false }],
  'no-shadow': 'error',
  'no-var': 'error',
  'no-else-return': 'error',
  'object-shorthand': 'error',
  'prefer-const': 'error',
  'prefer-template': 'error',
  'no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
};

// TypeScript's own versions of the rules it would otherwise misread, as with a type used as a value
const typescript = {
  'no-unused-vars': 'off',
  '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
  'no-shadow': 'off',
  '@typescript-eslint/no-shadow': 'error',
};

// The Universe came in whole from a page of its own, in long files with short names. Its style rules
// wait until it is split up; the rules that catch mistakes hold for it as for every game.
const arrivedWhole = {
  ...Object.fromEntries(Object.keys(sizeAndComplexity).map((rule) => [rule, 'off'])),
  'id-length': 'off',
  'no-nested-ternary': 'off',
  'no-param-reassign': 'off',
  'no-shadow': 'off',
  eqeqeq: ['error', 'always', { null: 'ignore' }],
  'local/no-raw-hex': 'off',
};

const comments = {
  'no-warning-comments': [
    'error',
    { terms: ['todo', 'fixme', 'xxx', 'hack'], location: 'anywhere' },
  ],
  'local/no-jsdoc-blocks': 'error',
  'local/no-banner-comments': 'error',
};

const layout = {
  'local/blank-lines': 'error',
};

export default [
  // .claude/ holds Claude Code's own worktrees, copies of this repo it lints on its own; a package's
  // or a game's src/vendor/ holds another project's code, copied as it ships (tools/vendor/)
  {
    ignores: [
      'node_modules/',
      'dist/',
      'coverage/',
      '**/assets/**',
      '.claude/',
      'apps/web/packages/*/src/vendor/',
      'apps/web/games/*/src/vendor/',
    ],
  },
  js.configs.recommended,
  prettier,
  {
    plugins: { local: localRules },
    languageOptions: { ecmaVersion: 'latest', sourceType: 'module', globals: globals.node },
    rules: { ...sizeAndComplexity, ...readability, ...comments, ...layout },
  },
  ...tseslint.configs.recommended.map((config) => ({ ...config, files: ['**/*.{ts,tsx}'] })),
  {
    files: ['**/*.{ts,tsx}'],
    plugins: reactHooks.configs.flat.recommended.plugins,
    rules: { ...reactHooks.configs.flat.recommended.rules, ...typescript },
  },
  {
    files: ['apps/web/**/*.{js,ts,tsx}'],
    ignores: ['apps/web/**/test/**', 'apps/web/arcade/vite.config.ts'],
    languageOptions: { globals: globals.browser },
    rules: { 'local/no-raw-hex': 'error' },
  },
  {
    files: ['apps/web/games/*/src/art/**/*.js'],
    rules: { 'local/no-raw-hex': 'off' },
  },
  {
    files: ['apps/web/games/the-universe/src/**/*.js'],
    ignores: [
      'apps/web/games/the-universe/src/{art,data,hud,input,land,motion,photo,sound}/**/*.js',
      'apps/web/games/the-universe/src/view/{suit,craft,sculpt}/**/*.js',
      'apps/web/games/the-universe/src/sim/{clear-air,dawn-story,era-text,galaxy-history,galaxy-words,scale,star-fate}.js',
      'apps/web/games/the-universe/src/view/{dawn,dawn-timeline,galaxy-looks,grain,landing-dust,lean,plant-pace,rehearsal,soft-picture,spray,steady-pace,torch}.js',
    ],
    rules: arrivedWhole,
  },
  {
    files: ['**/test/**/*.{js,ts,tsx}'],
    languageOptions: { globals: { ...globals.node, ...globals.browser } },
    rules: {
      'max-lines-per-function': 'off',
      'max-lines': ['error', { max: 250, skipBlankLines: true, skipComments: true }],
      'max-nested-callbacks': ['error', 4],
    },
  },
];
