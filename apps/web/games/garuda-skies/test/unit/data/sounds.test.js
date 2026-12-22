import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { SOUNDS } from '../../../src/data/sounds.js';

const SRC = join(import.meta.dirname, '../../../src');

const code = readdirSync(SRC, { recursive: true })
  .filter((file) => file.endsWith('.js'))
  .map((file) => readFileSync(join(SRC, file), 'utf8'))
  .join('\n');

// a sound is named where it is played, or as the cue of a button
const NAMED = /(?:\b(?:play|cue)\(\s*|\bcue: |\bcue \?\? )'(\w+)'/g;
const used = [...new Set([...code.matchAll(NAMED)].map((match) => match[1]))];

describe('sounds', () => {
  it('has a recipe for every sound the game asks for by name', () => {
    expect(used.length).toBeGreaterThan(20);
    expect(used.filter((name) => !SOUNDS[name])).toEqual([]);
  });

  it('makes each one of parts that last and can be heard', () => {
    const silent = Object.entries(SOUNDS).filter(
      ([, parts]) => !parts.every((part) => part.seconds > 0 && part.volume > 0),
    );

    expect(silent).toEqual([]);
  });
});
