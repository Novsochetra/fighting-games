import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const SRC = join(import.meta.dirname, '../../src');

// Phones on Chrome 85 and Safari 14 lack these, and a build lowers syntax, never a missing method.
const NEWER = [
  '.at(',
  '.findLast(',
  '.findLastIndex(',
  '.toReversed(',
  '.toSorted(',
  'Object.hasOwn(',
  'structuredClone(',
];

const files = readdirSync(SRC, { recursive: true }).filter((file) => file.endsWith('.js'));

describe('the game on an older phone', () => {
  it('calls nothing those phones lack', () => {
    const calls = files.flatMap((file) => {
      const code = readFileSync(join(SRC, file), 'utf8');

      return NEWER.filter((name) => code.includes(name)).map((name) => `${file}: ${name}`);
    });

    expect(files.length).toBeGreaterThan(200);
    expect(calls).toEqual([]);
  });
});
