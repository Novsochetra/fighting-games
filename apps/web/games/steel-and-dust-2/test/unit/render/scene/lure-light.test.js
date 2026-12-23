import { describe, expect, it } from 'vitest';
import { trailBeads } from '../../../../src/render/scene/lure-body.js';
import {
  breathOf,
  drawLureLight,
  drawLureNear,
  drawLuresBelow,
  lightBelow,
} from '../../../../src/render/scene/lure-light.js';
import { glowStep } from '../../../../src/render/scene/lure-stamps.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const FLOOR = 184;
const terrain = { heights: null, platforms: [], water: [] };
const lure = {
  state: 'waiting',
  x: 200.4,
  y: 140.6,
  heading: 0.1,
  streams: false,
  behind: 0,
  time: 40,
  glow: 1,
  trail: Array.from({ length: 20 }, (_, i) => ({ x: 170 + i * 1.5, y: 142 })),
};
const HERS = {
  ...Object.fromEntries([0, 1, 2, 3].map((i) => [`her-light-${i}`, [52, 23]])),
  ...Object.fromEntries([0, 1, 2, 3].map((i) => [`her-wait-${i}`, [23, 52]])),
  'her-halo': [84, 84],
  'her-halo-small': [44, 44],
  'her-pool': [86, 13],
};

function painted(over = {}, { sprites = picturesOf(HERS), draw = drawLureLight } = {}) {
  const recorder = pictureRecorder();
  const { context } = recorder.painter;
  // the stand-ins paint straight on the context, a run of pixels at a time
  context.fillRect = (x, y, width, height) =>
    recorder.rects.push({ x, y, width, height, alpha: context.globalAlpha });
  const game = { lures: [{ ...lure, ...over }], terrain, ...over.game };
  draw(recorder.painter, { game, backdrop: { zoneScenes: { fx: sprites } }, cameraX: 0 });

  return recorder;
}

describe('her light on the road', () => {
  it('lays its pool on the floor and its halo round her, she herself over both', () => {
    const { drawn } = painted();
    const [pool, halo, her] = drawn;

    expect(drawn.map(({ name }) => name)).toEqual(['her-pool', 'her-halo', 'her-wait-1']);
    expect(pool.y + pool.height / 2).toBeCloseTo(FLOOR + 1, -1);
    expect(halo).toMatchObject({ x: 200 - 42, y: 141 - 42, blend: 'lighter' });
    expect(her).toMatchObject({ x: 200 - 11, y: 141 - 8, blend: 'lighter' });
  });

  it('streams out behind her as she goes, her heart where she is either way', () => {
    const [right] = painted({ heading: 1.4, streams: true }).drawn.slice(-1);
    const [left] = painted({ heading: -1.4, streams: true }).drawn.slice(-1);

    expect(right).toMatchObject({ name: 'her-light-1', x: 200 - 43 });
    expect(right.isFlipped).toBeFalsy();
    expect(left).toMatchObject({ isFlipped: true, x: 200 - 8 });
  });

  it('never hangs down through the floor she is over', () => {
    const [her] = painted({ y: 160 }).drawn.slice(-1);

    expect(her.y + her.height).toBeLessThanOrEqual(FLOOR + 2);
    expect(her.rows).toBeLessThan(52);
  });

  it('lights the floor less the higher she is, and none of it from far up', () => {
    const poolAt = (y) => painted({ y }).drawn.find(({ name }) => name === 'her-pool')?.alpha ?? 0;

    expect(poolAt(150)).toBeGreaterThan(poolAt(100));
    expect(poolAt(60)).toBe(0);
  });

  it('is drawn in code while its pictures are not in, a whole pixel at a time', () => {
    const { drawn, rects } = painted({}, { sprites: {} });

    expect(drawn).toEqual([]);
    expect(rects.length).toBeGreaterThan(300);
    expect(rects.every(({ width, height }) => width % 1 === 0 && height % 1 === 0)).toBe(true);
  });

  it('falls faintly on whoever is near, over them', () => {
    const near = painted({}, { draw: drawLureNear }).rects;

    expect(near.length).toBeGreaterThan(50);
    expect(Math.max(...near.map(({ alpha }) => alpha))).toBeLessThan(0.25);
  });

  it('is drawn under the ground of the zone while a stop keeps her behind it, and only there', () => {
    const sharesAt = (behind) => {
      const under = (painter, scene) => drawLureLight(painter, { ...scene, behind: true });

      return [under, drawLureLight].map(
        (draw) =>
          painted({ behind }, { draw }).drawn.find(({ name }) => name === 'her-wait-1')?.alpha,
      );
    };

    expect(sharesAt(0)).toEqual([undefined, 1]);
    expect(sharesAt(1)).toEqual([1, undefined]);
    expect(sharesAt(0.25)).toEqual([0.25, 0.75]);
  });

  it('is not there before she kindles, after she has gone, or far off the screen', () => {
    for (const over of [{ state: 'unlit' }, { state: 'gone' }, { x: 900 }]) {
      const { drawn, rects } = painted(over);
      expect([...drawn, ...rects]).toEqual([]);
    }
  });

  it('swells while she waits, as if she called', () => {
    const breaths = (state) =>
      Array.from({ length: 420 }, (_, time) => breathOf({ glow: 1, time, state }));

    expect(Math.max(...breaths('waiting'))).toBeGreaterThan(Math.max(...breaths('drifting')));
    expect(Math.min(...breaths('drifting'))).toBeGreaterThan(0.6);
  });
});

describe('the trail of where she was', () => {
  it('thins and pales the older it is, and goes out in beads', () => {
    const beads = trailBeads(lure);
    const [oldest, newest] = [beads[0], beads.at(-1)];

    expect(newest.size).toBeGreaterThan(oldest.size);
    expect(newest.share).toBeGreaterThan(oldest.share);
    expect(beads.length).toBeLessThan(lure.trail.length);
  });
});

describe('a round light made in code', () => {
  it('steps down from its heart to nothing before its edge', () => {
    const glow = { width: 40, height: 40, power: 1.5 };
    const row = Array.from({ length: 40 }, (_, x) => glowStep(x, 20, glow));

    expect(row[20]).toBeGreaterThanOrEqual(7);
    expect([row[0], row[39]]).toEqual([0, 0]);
    expect(row.slice(1, 21).every((step, i) => step >= row[i] - 1)).toBe(true);
    expect(new Set(row).size).toBeGreaterThan(5);
  });
});

describe('her light far down in a bay', () => {
  const bay = { from: 100, to: 220, x: 122, y: 160, heading: 1, streams: true, seen: true };
  const alphaAt = (time, x) => lightBelow({ ...bay, time, x }).alpha;

  it('kindles by one wall, and goes in at the other', () => {
    expect(alphaAt(0, 122)).toBe(0);
    expect(alphaAt(20, 122)).toBeCloseTo(0.5);
    expect(alphaAt(200, 160)).toBe(1);
    expect(alphaAt(300, 218)).toBeLessThan(0.1);
  });

  it('is only drawn once it has been set off', () => {
    const draw = (seen) =>
      painted(
        { game: { lures: [], luresBelow: [{ ...bay, seen, time: 100 }] } },
        { draw: drawLuresBelow },
      ).drawn.map(({ name }) => name);

    expect(draw(false)).toEqual([]);
    expect(draw(true)).toEqual(['her-halo-small', expect.stringMatching(/^her-light-/)]);
  });
});
