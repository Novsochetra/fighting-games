import { existsSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { SCORES } from '../../../src/data/scores/index.js';

const GAME = path.resolve(import.meta.dirname, '../../..');
const scored = MISSIONS.filter(({ score }) => score);
const songs = Object.entries(SCORES).flatMap(([name, score]) =>
  Object.entries(score).map(([part, song]) => [`${name}, ${part}`, song]),
);

describe('the scores', () => {
  it('has a song for every zone of a road that names one, its boss and its loot', () => {
    expect(scored.map(({ theme }) => theme)).toEqual(
      expect.arrayContaining([
        'phnomDa',
        'samborPreiKuk',
        'bengMealea',
        'neakPean',
        'preahKhan',
        'banteayChhmar',
      ]),
    );
    for (const { score, zones } of scored) {
      expect(Object.keys(SCORES[score]).sort()).toEqual(
        [...zones.map(({ scene }) => scene), 'boss', 'peace'].sort(),
      );
    }
  });

  it.each(songs)('%s has every file it names', (_, { layers, answers }) => {
    for (const file of [...Object.keys(layers), answers.file]) {
      expect(existsSync(path.join(GAME, file)), file).toBe(true);
    }
  });

  it.each(songs)('%s is heard whatever the fight', (_, { layers }) => {
    for (const heat of [0, 1, 2]) {
      expect(Object.values(layers).some((loud) => loud[heat] > 0)).toBe(true);
    }
  });
});
