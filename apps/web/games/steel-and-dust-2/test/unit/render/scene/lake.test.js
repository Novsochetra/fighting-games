import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLake, drawLakeFront } from '../../../../src/render/scene/lake.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const strip = (name, width, height) => ({
  ready: true,
  image: { width, height, recordingId: () => `img(${name})` },
});
const LAKE_STRIPS = { water: strip('lake.png', 100, 48), front: strip('lake-front.png', 100, 20) };
const OPEN = { from: 200, to: 900, level: LAKE.level, lake: true };

function record(draw, options) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), { lake: LAKE_STRIPS, tick: 0, ...options });

  return log;
}

const drawsOf = (log, name) =>
  log
    .filter((call) => call.startsWith(`drawImage(img(${name})`))
    .map((call) => call.slice('drawImage('.length, -1).split(',').slice(1).map(Number));

describe('the lake', () => {
  it('lays its water from bank to bank on its surface row, cut off at the banks and the screen', () => {
    const log = record(drawLake, { water: [OPEN], cameraX: 150 });
    const draws = drawsOf(log, 'lake.png');

    expect(log).toContain(`rect(200,${LAKE.surface},334,48)`);
    expect(draws.every(([, y]) => y === LAKE.surface)).toBe(true);
    expect(draws[0][0]).toBeLessThanOrEqual(200);
    expect(draws.at(-1)[0]).toBeLessThan(534);
  });

  it('runs its water on under both piers of a lake whose swell laps past its banks', () => {
    const lake = { ...LAKE_STRIPS, laps: true };

    expect(record(drawLake, { water: [OPEN], cameraX: 150, lake })).toContain(
      `rect(184,${LAKE.surface},350,48)`,
    );
    expect(record(drawLake, { water: [OPEN], cameraX: 800, lake })).toContain(
      `rect(800,${LAKE.surface},116,48)`,
    );
  });

  it('lays its near swell over the boats on its own row', () => {
    const draws = drawsOf(record(drawLakeFront, { water: [OPEN], cameraX: 300 }), 'lake-front.png');

    expect(draws.length).toBeGreaterThan(0);
    expect(draws.every(([, y]) => y === LAKE.swell)).toBe(true);
  });

  it('runs its swell on past each bank, thinning out, never ending on a straight cut', () => {
    const log = record(drawLakeFront, { water: [OPEN], cameraX: 100 });
    const slices = drawsOf(log, 'lake-front.png').filter((args) => args.length === 8);
    const alphas = log
      .filter((call) => call.startsWith('globalAlpha='))
      .map((call) => Number(call.split('=')[1]));
    const fading = alphas.filter((alpha) => alpha < 1);

    expect(slices.map(([, , , , x]) => x).sort((left, right) => right - left)).toEqual([
      198, 196, 194, 192, 190, 188, 186, 184,
    ]);
    expect(fading).toEqual([...fading].sort((left, right) => right - left));
    expect(log.at(-1)).toBe('globalAlpha=1');
  });

  it('laps past each bank in whole rows, none of them thinned, where a lake asks (`laps`)', () => {
    const lake = { ...LAKE_STRIPS, laps: true };
    const log = record(drawLakeFront, { water: [OPEN], cameraX: 100, lake });
    const past = drawsOf(log, 'lake-front.png').filter(([, , , , x]) => x < OPEN.from);

    expect(past.length).toBeGreaterThan(0);
    expect(past.every(([, , , rows]) => rows === 1)).toBe(true);
    expect(log.some((call) => call.startsWith('globalAlpha='))).toBe(false);
  });

  it('paints nothing over a moat, off screen, or before its strips load', () => {
    const moat = { from: 300, to: 344, level: 224 };
    const unloaded = { water: { ...LAKE_STRIPS.water, ready: false }, front: LAKE_STRIPS.front };

    expect(record(drawLake, { water: [moat], cameraX: 200 })).toEqual([]);
    expect(record(drawLake, { water: [OPEN], cameraX: 2000 })).toEqual([]);
    expect(record(drawLake, { water: [OPEN], cameraX: 150, lake: unloaded })).toEqual([]);
  });
});
