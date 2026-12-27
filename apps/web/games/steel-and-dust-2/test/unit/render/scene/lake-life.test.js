import { describe, expect, it } from 'vitest';
import { LAKE_LIFE } from '../../../../src/data/lake-life.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeLife } from '../../../../src/render/scene/lake-life.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const lake = [{ from: 0, to: 2000, level: 196, lake: true }];
const convoy = [
  { x: 560, width: 168 },
  { x: 760, width: 112 },
];
const LEAP_START = LAKE_LIFE.leapEvery * 7;
const leap = { period: 7, open: true, lead: true, reach: 30, facing: 1 };

function record(tickCount, { water = lake, cameraX = 500, fishLeap = leap } = {}) {
  const { context, log } = createRecordingContext(null);
  drawLakeLife(createPainter(context), {
    game: { tickCount, terrain: { water }, boats: convoy, fishLeap },
    sheets,
    cameraX,
  });

  return log;
}

// where a fish leaps, read back from its frame's left edge (its anchor is 13 of 26 columns in)
const fishLeaps = (log) =>
  log.flatMap((call) => (call.includes('fish.png') ? [Number(call.split(',')[5]) + 13] : []));

const draws = (log, file) => log.filter((call) => call.startsWith(`drawImage(img(${file})`)).length;

describe('life on the open lake', () => {
  it('sends a flock of egrets across the sky', () => {
    expect(draws(record(LAKE_LIFE.flockEvery * 3 + 200), 'egret.png')).toBe(LAKE_LIFE.flockSize);
  });

  it('keeps the egrets in the sky past the lake, at the piers and the pool, so none blinks out', () => {
    const pastTheLake = record(LAKE_LIFE.flockEvery * 3 + 200, { cameraX: 5000 });

    expect(draws(pastTheLake, 'egret.png')).toBe(LAKE_LIFE.flockSize);
    expect(draws(pastTheLake, 'fish.png')).toBe(0);
  });

  it("keeps a road's egrets to its lake where the lake says how far they are seen", () => {
    const water = [{ ...lake[0], egrets: 200, wash: 'silt' }];
    const at = (cameraX) => record(LAKE_LIFE.flockEvery * 3 + 200, { water, cameraX });

    expect(draws(at(1900), 'pd-egret.png')).toBe(LAKE_LIFE.flockSize);
    expect(at(2100)).toContain('globalAlpha=0.5');
    expect(at(2200)).toEqual([]);
  });

  it('keeps them over the water alone, not a step past it, where that reach is nothing', () => {
    const water = [{ ...lake[0], from: 400, egrets: 0 }];
    const at = (cameraX) =>
      draws(record(LAKE_LIFE.flockEvery * 3 + 200, { water, cameraX }), 'egret.png');

    expect([15, 17, 1999, 2001].map(at)).toEqual([0, 3, 3, 0]);
  });

  it("flies an old moat's own birds, strung out as far and as high as they ask, with no fish", () => {
    const water = [{ ...lake[0], wash: 'teal' }];
    const flock = record(LAKE_LIFE.flockEvery * 3 + 200, { water });
    const [first, second] = flock
      .filter((call) => call.startsWith('drawImage(img(sp-egret.png)'))
      .map((call) => call.split(',').slice(5, 7).map(Number));

    expect(draws(flock, 'sp-egret.png')).toBe(LAKE_LIFE.flockSize);
    expect(draws(flock, 'egret.png')).toBe(0);
    expect([second[0] - first[0], first[1] - second[1]]).toEqual([26, 7]);
    expect(draws(record(LEAP_START, { water }), 'fish.png')).toBe(0);
  });

  it('is still, with neither birds nor fish, where its lake says so, and over a dry bed', () => {
    const tick = LAKE_LIFE.flockEvery * 3 + 200;
    for (const more of [{ wash: 'still', egrets: false }, { dry: true }]) {
      const water = [{ ...lake[0], ...more }];

      expect(record(tick, { water })).toEqual([]);
      expect(record(LEAP_START, { water })).toEqual([]);
    }
  });

  it('has a fish leap for a moment, then the water is still until the next', () => {
    const leaping = [0, LAKE_LIFE.leapTicks * 3, LAKE_LIFE.leapTicks * 4].map((age) =>
      draws(record(LEAP_START + age), 'fish.png'),
    );

    expect(leaping).toEqual([1, 1, 0]);
  });

  it('draws the leap the sim placed beside its hull, the same spot all through it', () => {
    const ages = Array.from({ length: LAKE_LIFE.leapTicks * 4 }, (_, age) => age);
    const spots = ages.flatMap((age) =>
      fishLeaps(record(LEAP_START + age, { cameraX: 500 + age * 2 })),
    );

    expect(spots).toHaveLength(ages.length);
    expect(new Set(spots)).toEqual(new Set([760 + 112 + 30]));
  });

  it('draws no fish for a leap with no open water, or one placed in another period', () => {
    expect(draws(record(LEAP_START, { fishLeap: { ...leap, open: false } }), 'fish.png')).toBe(0);
    expect(draws(record(LEAP_START, { fishLeap: { ...leap, period: 6 } }), 'fish.png')).toBe(0);
    expect(draws(record(LEAP_START, { fishLeap: null }), 'fish.png')).toBe(0);
  });

  it('draws the same frame for the same tick, so a replay draws it again', () => {
    expect(record(4321)).toEqual(record(4321));
  });

  it('draws nothing on a road with no lake', () => {
    expect(record(200, { water: [] })).toEqual([]);
  });
});
