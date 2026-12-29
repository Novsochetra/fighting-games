import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN_DECKS } from '../../../src/data/backdrops/phnom-banan-decks.js';
import { PHNOM_BANAN as BACKDROP } from '../../../src/data/backdrops/phnom-banan.js';
import { PHNOM_BANAN_SHORE_DRESS } from '../../../src/data/backdrops/phnom-banan-dress-shore.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { RIVERBANK } from '../../../src/data/missions/specs/26-phnom-banan-river.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const pieces = Object.entries(PHNOM_BANAN_SHORE_DRESS);
const framesOf = (name, { frames }) => (frames ?? [`dress/${name}`]).map(read);
const decks = Object.entries(PHNOM_BANAN_DECKS).filter(([name]) => name.startsWith('pbRiver'));
const mission = MISSIONS.find(({ theme }) => theme === 'phnomBanan');
const { left } = mission.zones[0];

const badHues = (image) => paintedHues(image).filter((hue) => isPlum(hue) || isEmerald(hue));
const topAt = (offset) => 184 - groundAt(mission.terrain, left + offset);

describe("the Riverbank's own pieces", () => {
  it('keep to sixteen colours, none of them plum or emerald', () => {
    const painted = [...pieces.flatMap(([name, piece]) => framesOf(name, piece))];

    for (const image of [...painted, ...decks.map(([, { file }]) => read(file))]) {
      expect(paintedHues(image).length).toBeLessThanOrEqual(16);
      expect(badHues(image)).toEqual([]);
    }
  });

  it('move without a jump: every frame of a piece is one size', () => {
    for (const [name, piece] of pieces) {
      const sizes = framesOf(name, piece).map(({ width, height }) => `${width}x${height}`);

      expect(new Set(sizes).size, name).toBe(1);
    }
  });

  it('are all known by the backdrop, on the road, on the water and under it', () => {
    const { dress, flood } = RIVERBANK;
    const set = [...dress, ...flood.floats, ...flood.drowned.things].map(([, name]) => name);

    expect(set.filter((name) => !BACKDROP.dress[name])).toEqual([]);
  });

  it('give its decks a surface to walk and posts down to their last row', () => {
    expect(decks.map(([name]) => name)).toEqual(['pbRiverStage144', 'pbRiverPerch48']);
    for (const [name, { file, walk }] of decks) {
      const image = read(file);
      const row = (y) => Array.from({ length: image.width }, (_, x) => image.alpha(x, y));

      expect(row(walk).filter(Boolean).length, name).toBeGreaterThan(image.width * 0.9);
      expect(row(image.height - 1).some(Boolean), name).toBe(true);
    }
  });
});

describe('the Riverbank', () => {
  it('never lies flat for a whole screen past its first', () => {
    for (let offset = 60; offset + 192 < 1152; offset += 32) {
      const tops = Array.from({ length: 25 }, (_, i) => topAt(offset + i * 8));

      expect(new Set(tops).size, `from ${offset}`).toBeGreaterThanOrEqual(2);
    }
  });

  it('sets every cover on level ground', () => {
    for (const [offset, name, { width }] of RIVERBANK.covers) {
      const tops = [-width / 2, 0, width / 2 - 1].map((aside) => topAt(offset + aside));

      expect(new Set(tops).size, name).toBe(1);
    }
  });
});
