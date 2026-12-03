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
    const leaps = (boats) =>
      Array.from({ length: 20 }, (_, period) => LAKE_LIFE.leapEvery * period).reduce(
        (sum, tick) => sum + draws(record(tick, lake, 500, boats), 'fish.png'),
        0,
      );

    expect(leaps([])).toBeGreaterThan(0);
    expect(leaps([{ x: 480, width: 440 }])).toBe(0);
  });

  it('draws the same frame for the same tick, so a replay draws it again', () => {
    expect(record(4321)).toEqual(record(4321));
  });

  it('draws nothing away from the lake', () => {
    expect(record(200, [])).toEqual([]);
    expect(record(200, lake, 5000)).toEqual([]);
  });
});
