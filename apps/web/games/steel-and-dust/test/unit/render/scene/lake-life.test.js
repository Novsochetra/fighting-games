import { describe, expect, it } from 'vitest';
import { LAKE_LIFE } from '../../../../src/data/lake-life.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeLife } from '../../../../src/render/scene/lake-life.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const lake = [{ from: 0, to: 2000, level: 196, lake: true }];

function record(tickCount, water = lake, cameraX = 500, boats = []) {
  const { context, log } = createRecordingContext(null);
  drawLakeLife(createPainter(context), {
    game: { tickCount, terrain: { water }, boats },
    sheets,
    cameraX,
  });

  return log;
}

// where a fish leaps, read back from its frame's left edge, or for a fish turned round from the edge
// it is turned about (its anchor is 13 of 26 columns in)
const fishX = (log, i) =>
  log[i - 1] === 'scale(-1,1)'
    ? Number(log[i - 2].slice('translate('.length).split(',')[0]) - 14
    : Number(log[i].split(',')[5]) + 13;
const fishLeaps = (log) =>
  log.flatMap((call, i) => (call.includes('fish.png') ? [fishX(log, i)] : []));

const draws = (log, file) => log.filter((call) => call.startsWith(`drawImage(img(${file})`)).length;

describe('life on the open lake', () => {
  it('sends a flock of egrets across the sky', () => {
    expect(draws(record(LAKE_LIFE.flockEvery * 3 + 200), 'egret.png')).toBe(LAKE_LIFE.flockSize);
  });

  it('has a fish leap for a moment, then the water is still until the next', () => {
    const start = LAKE_LIFE.leapEvery * 7;
    const leaping = [0, LAKE_LIFE.leapTicks * 3, LAKE_LIFE.leapTicks * 4].map((age) =>
      draws(record(start + age), 'fish.png'),
    );

    expect(leaping[0] + leaping[1]).toBeGreaterThan(0);
    expect(leaping[2]).toBe(0);
  });

  it("leaps a fish from open water only, never out of a boat's deck", () => {
    const hull = { x: 480, width: 440 };
    const periods = Array.from({ length: 20 }, (_, period) => LAKE_LIFE.leapEvery * period);
    const fishAt = (boats) => periods.flatMap((tick) => fishLeaps(record(tick, lake, 500, boats)));

    expect(fishAt([]).length).toBeGreaterThan(0);
    for (const x of fishAt([hull])) {
      expect(x < hull.x - 12 || x > hull.x + hull.width + 12, `${x}`).toBe(true);
    }
  });

  it('leaps from the open water left between the hulls, as often as from an empty lake', () => {
    const convoy = [
      { x: 560, width: 168 },
      { x: 754, width: 112 },
    ];
    const periods = Array.from({ length: 20 }, (_, period) => LAKE_LIFE.leapEvery * period);
    const fishAt = (boats) => periods.flatMap((tick) => fishLeaps(record(tick, lake, 500, boats)));

    expect(fishAt(convoy)).toHaveLength(fishAt([]).length);
    for (const x of fishAt(convoy)) {
      expect(
        convoy.every((boat) => x < boat.x - 12 || x > boat.x + boat.width + 12),
        `${x}`,
      ).toBe(true);
    }
  });

  it("keeps a leaping fish where it sprang while a raiders' boat races in over the water", () => {
    const start = LAKE_LIFE.leapEvery * 7;
    const ages = Array.from({ length: LAKE_LIFE.leapTicks * 4 }, (_, age) => age);
    const raidersAt = (age) => ({ x: 900 - age * 12, width: 120, raiders: [] });
    const spots = ages.flatMap((age) =>
      fishLeaps(record(start + age, lake, 500, [raidersAt(age)])),
    );

    expect(spots).toHaveLength(ages.length);
    expect(new Set(spots).size).toBe(1);
  });

  it('keeps a leaping fish where it sprang beside the convoy while the camera pans', () => {
    const start = LAKE_LIFE.leapEvery * 7;
    const convoy = [
      { x: 560, width: 168 },
      { x: 760, width: 112 },
    ];
    const ages = Array.from({ length: LAKE_LIFE.leapTicks * 4 }, (_, age) => age);
    const spots = ages.flatMap((age) =>
      fishLeaps(record(start + age, lake, 500 + age * 2, convoy)),
    );

    expect(spots).toHaveLength(ages.length);
    expect(new Set(spots).size).toBe(1);
  });

  it('draws the same frame for the same tick, so a replay draws it again', () => {
    expect(record(4321)).toEqual(record(4321));
  });

  it('draws nothing away from the lake', () => {
    expect(record(200, [])).toEqual([]);
    expect(record(200, lake, 5000)).toEqual([]);
  });
});
