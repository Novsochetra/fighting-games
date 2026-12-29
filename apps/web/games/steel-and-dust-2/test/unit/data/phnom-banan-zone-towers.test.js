import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { FIRE_KINDS } from '../../../src/data/bat-stream.js';
import { PHNOM_BANAN as BACKDROP } from '../../../src/data/backdrops/phnom-banan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { FIVE_TOWERS } from '../../../src/data/missions/specs/26-phnom-banan-towers.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { isEmerald, isPlum, paintedHues } from '../../support/png-hues.js';
import { pngSize } from '../../support/png-size.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const read = (path) => readPngAlpha(`${folder}${path}.png`);
const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const zone = mission.zones.at(-1);
const scene = BACKDROP.scenes.towers;
const ROAD = 184;
const SCREEN = { width: 384, height: 216 };
// the bars over the picture: from column, to column, last row
const BARS = [
  [60, 160, 26],
  [168, 216, 26],
];
// where each tower's crown stands on the screen, and how wide a strip of sky is left beside it
const CROWNS = [19, 72, 142, 212, 270];

const topOf = (image, x) =>
  Array.from({ length: image.height }, (_, y) => y).find((y) => image.alpha(x, y) > 0);
const fires = mission.fires
  .filter(({ x }) => x >= zone.left)
  .map(({ x, ...fire }) => ({
    ...fire,
    x: x - zone.left,
  }));

describe('the evening behind the five towers', () => {
  const five = read('evening-five');

  it('is painted for one whole screen, a picture column to each of its columns', () => {
    const names = [scene.plate.name, ...scene.layers.map(({ name }) => name)];
    for (const name of names) {
      const { width, height } = pngSize(`${folder}${name}.png`);

      expect(width, name).toBeGreaterThanOrEqual(SCREEN.width);
      expect(height, name).toBe(SCREEN.height);
    }
  });

  it('keeps every crown under the bars, the middle one highest, with sky between them', () => {
    const tops = CROWNS.map((x) => topOf(five, x));

    for (const [from, to, last] of BARS) {
      for (let x = from; x < to; x++) {
        expect(topOf(five, x), `column ${x}`).toBeGreaterThan(last);
      }
    }

    expect(Math.min(...tops)).toBe(tops[2]);
    for (const [i, x] of CROWNS.slice(1).entries()) {
      const between = Math.round((CROWNS[i] + x) / 2);
      expect(topOf(five, between), `between ${CROWNS[i]} and ${x}`).toBeGreaterThan(tops[i] + 8);
    }
  });

  it('has no plum and no emerald', () => {
    for (const name of ['evening-sky', 'evening-clouds', 'evening-plain', 'evening-five']) {
      const wrong = paintedHues(read(name)).filter((hue) => isPlum(hue) || isEmerald(hue));

      expect(wrong, name).toEqual([]);
    }
  });

  it('lights a lamp in every doorway once the boss has yielded, and none before', () => {
    const lamps = scene.afterBoss.flatMap(({ loops = [] }) => loops)[0];
    const [frame] = lamps.frames.map((name) => read(`fx/${name}`));
    const left = lamps.x - (frame.width >> 1);

    for (const x of CROWNS) {
      expect(topOf(frame, x - left), `the tower at ${x}`).toBeDefined();
    }

    expect(JSON.stringify(scene.ambient)).not.toContain(lamps.frames[0]);
  });
});

// a worn slab is this much lower at its round corners
const WORN = 3;

describe('the paving of the five towers', () => {
  it('is painted as the ground lies: the row one walks on is painted in every column', () => {
    const paving = read('dress/tw-paving');
    const { sink } = BACKDROP.dress['tw-paving'];
    const highest = Math.max(...FIVE_TOWERS.ground.map(([, rise]) => rise));

    expect(paving.width).toBeGreaterThanOrEqual(SCREEN.width);
    for (let x = 0; x < SCREEN.width; x += 4) {
      const rise = ROAD - groundAt(mission.terrain, zone.left + x);

      const edge = highest - rise;

      expect(paving.alpha(x, edge + WORN), `column ${x}`).toBe(255);
      expect(topOf(paving, x), `column ${x}`).toBeLessThanOrEqual(edge + WORN);
      // leaves may stand a little over the edge they hang from, stone never
      expect(edge - topOf(paving, x), `column ${x}`).toBeLessThanOrEqual(12);
    }

    expect(sink).toBe(paving.height);
  });

  it('steps down to the court and up again by no more than a hero walks up', () => {
    const rises = FIVE_TOWERS.ground.map(([, rise]) => rise);

    for (const [i, rise] of rises.slice(1).entries()) {
      expect(Math.abs(rise - rises[i])).toBeLessThanOrEqual(8);
    }
  });

  it('has three fires of two kinds, the middle one lowest, each in a gap between two towers', () => {
    const rises = fires.map(({ x }) => ROAD - groundAt(mission.terrain, zone.left + x));

    expect(fires).toHaveLength(3);
    expect(new Set(fires.map(({ kind }) => kind)).size).toBe(2);
    expect(rises[1]).toBeLessThan(Math.min(rises[0], rises[2]));
    for (const { x, kind } of fires) {
      expect(FIRE_KINDS[kind], kind).toBeDefined();
      expect(Math.min(...CROWNS.map((crown) => Math.abs(crown - x))), `${x}`).toBeGreaterThan(24);
    }
  });

  it('keeps its low stones and stubs clear of the fires', () => {
    // a cover is placed by its middle, a stub by its left end
    const covers = FIVE_TOWERS.covers.map(([at, , { width }]) => [at - width / 2, width]);
    const stubs = FIVE_TOWERS.platforms.map(({ at, width }) => [at, width]);

    for (const [at, width] of [...covers, ...stubs]) {
      for (const { x } of fires) {
        expect(x < at - 8 || x > at + width + 8, `${at} by the fire at ${x}`).toBe(true);
      }
    }
  });

  it('paints its stones, bowls and flames in sixteen colours, none plum or emerald', () => {
    const names = ['dress/hide-tower-cornice', 'dress/hide-tower-laterite', 'fx/fire-tower'];
    for (const name of [...names, 'fx/flame-tower', 'fx/flame-altar']) {
      const hues = paintedHues(read(name));

      expect(hues.length, name).toBeLessThanOrEqual(16);
      expect(
        hues.filter((hue) => isPlum(hue) || isEmerald(hue)),
        name,
      ).toEqual([]);
    }
  });
});

describe('the edge of the paving as the hoist comes up behind it', () => {
  const { shaft, carrier } = BACKDROP.rides.pbHoist;
  const front = shaft.layers.filter((layer) => layer.front).map(({ name }) => name);

  it('passes before the platform on the ride, and is the same edge that hides it at rest', () => {
    expect(front).toContain(carrier.lip);
    expect(front).toContain('ride/pb-well-bowl-0');
  });

  it('is the paving itself, pixel for pixel', () => {
    const [lip, paving] = [read(carrier.lip), read('dress/tw-paving')];
    const shift = 36;

    for (let x = 0; x < 110; x += 3) {
      for (let y = 0; y < paving.height; y += 3) {
        expect(lip.colorKey(x + shift, y), `${x}, ${y}`).toBe(paving.colorKey(x, y));
      }
    }
  });
});
