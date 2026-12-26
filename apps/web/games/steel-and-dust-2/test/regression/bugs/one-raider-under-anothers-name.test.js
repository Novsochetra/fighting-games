import { readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';

const TYPES = join(dirname(fileURLToPath(import.meta.url)), '../../../src/data/enemies/types');

async function kindsByFile() {
  const files = readdirSync(TYPES);
  const sets = await Promise.all(files.map((file) => import(join(TYPES, file))));

  return sets.flatMap((set, i) =>
    Object.values(set).flatMap((kinds) => Object.keys(kinds).map((kind) => [kind, files[i]])),
  );
}

// Beng Mealea's Span Breaker once took the name of Banteay Srei's Stone Breaker, and his place with it
describe('the kinds of enemies', () => {
  it('are each named once, whichever mission they come from', async () => {
    const named = await kindsByFile();
    const kinds = named.map(([kind]) => kind);

    expect(named.filter(([kind], i) => kinds.indexOf(kind) !== i)).toEqual([]);
  });

  it('keep the Stone Breaker in Banteay Srei', () => {
    expect(ENEMY_TYPES.breaker.name).toBe('Stone Breaker');
  });
});
