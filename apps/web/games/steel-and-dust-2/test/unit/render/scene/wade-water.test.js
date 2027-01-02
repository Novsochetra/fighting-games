import { afterEach, describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawPools } from '../../../../src/render/scene/pool-water.js';
import {
  drawWadeWater,
  picturesOfWater,
  ringDashes,
} from '../../../../src/render/scene/wade-water.js';
import { RING_TICKS } from '../../../../src/sim/hazards/wading.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnRects } from '../ambient/ambient-recorder.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const THEME = 'bengMealea';
const SPAN = { from: 100, to: 220, wade: 0.6, level: 188, foot: 201 };
const { pool } = PAINTED_THEMES[THEME];
const missionIndex = MISSIONS.findIndex(({ theme }) => theme === THEME);
const hero = { x: 150, y: 200, facing: 1, scale: 1, state: 'idle', wading: SPAN };

const gameWith = (over = {}) => ({
  missionIndex,
  tickCount: 0,
  wading: { spans: [SPAN], rings: [] },
  fighters: [hero],
  ...over,
});

function rectsOf(game, cameraX = 0) {
  const { context, log } = createRecordingContext(null);
  drawWadeWater(createPainter(context), { game, backdrop: null, cameraX });

  return drawnRects(log);
}

describe('waded water', () => {
  afterEach(() => {
    delete pool.clear;
    delete pool.veil;
  });

  it('lies over the feet of whoever is in it, all along the span, down to its floor', () => {
    const [veil] = rectsOf(gameWith()).filter(({ color }) => color === pool.body);

    expect(veil).toMatchObject({ x: 100, y: 189, width: 120, height: 12 });
    expect(veil.alpha).toBeLessThan(0.6);
  });

  it('breaks in a pale line round his legs, and before him as he goes', () => {
    const lineOf = (state) =>
      rectsOf(gameWith({ fighters: [{ ...hero, state }] })).filter(
        ({ color }) => color === pool.line,
      );

    expect(lineOf('idle').every(({ y }) => y === 188)).toBe(true);
    expect(lineOf('run').some(({ x, y }) => y === 187 && x > 150)).toBe(true);
  });

  it('carries a ring that runs out both ways and fades', () => {
    const at = (time) => ringDashes({ x: 150, y: 188, size: 1, time });
    const [left, right] = at(20);

    expect(left.x + left.width).toBeLessThan(150);
    expect(right.x).toBeGreaterThan(150);
    expect(right.x).toBeGreaterThan(at(2)[1].x);
    expect(at(RING_TICKS - 1)[0].alpha).toBeLessThan(0.05);
  });

  it("draws its rings from the water's own pictures where they are in", () => {
    const recorder = pictureRecorder();
    const names = [0, 1, 2, 3, 4, 5].map((i) => [`ring-flood-${i}`, [43, 9]]);
    const sprites = picturesOf(Object.fromEntries(names));
    const ring = { x: 150, y: 188, size: 1, time: 13, water: 'flood' };
    const game = gameWith({ wading: { spans: [SPAN], rings: [ring] }, fighters: [] });
    drawWadeWater(recorder.painter, {
      game,
      backdrop: { zoneScenes: { fx: sprites } },
      cameraX: 0,
    });

    expect(recorder.drawn.map(({ name }) => name)).toEqual(['ring-flood-2']);
  });

  it('is nothing on a road without it, or off the screen', () => {
    expect(rectsOf(gameWith({ wading: { spans: [], rings: [] } }))).toEqual([]);
    expect(rectsOf(gameWith({ fighters: [] }), 600)).toEqual([]);
  });

  it('shows its own floor: the pool under it is clear and ends there', () => {
    const { context, log } = createRecordingContext(null);
    const scene = { shallows: [SPAN], theme: THEME, cameraX: 0, tick: 0 };
    drawPools(createPainter(context), scene);
    const [body] = drawnRects(log).filter(({ color }) => color === pool.body);

    expect(body).toMatchObject({ y: 188, height: 13 });
    expect(body.alpha).toBeLessThan(0.6);
  });

  it('is as clear as its colours say, behind whoever is in it and before him', () => {
    Object.assign(pool, { clear: 0.2, veil: 0.1 });
    const { context, log } = createRecordingContext(null);
    drawPools(createPainter(context), { shallows: [SPAN], theme: THEME, cameraX: 0, tick: 0 });
    const inBody = ({ color }) => color === pool.body;

    expect(drawnRects(log).find(inBody).alpha).toBe(0.2);
    expect(rectsOf(gameWith()).find(inBody).alpha).toBe(0.1);
  });
});

describe("a road's own water", () => {
  const named = MISSIONS.flatMap(({ theme, name, shallows = [] }) =>
    [...new Set(shallows.filter(({ water }) => water).map(({ water }) => water))].map((water) => [
      name,
      water,
      PAINTED_BACKDROPS[theme].fx,
    ]),
  );

  it.each(named)('has every ring and splash of it in its backdrop: %s, %s', (_, water, listed) => {
    expect(picturesOfWater(water)).toHaveLength(15);
    expect(listed).toEqual(expect.arrayContaining(picturesOfWater(water)));
  });

  it('is waded in Beng Mealea', () => {
    expect(named.map(([, water]) => water)).toContain('flood');
  });
});
