import { describe, expect, it } from 'vitest';
import { drawSurge, surgeDepth, surgeDrop } from '../../../../src/render/ride/shaft-surge.js';

const SURGE = { source: 200, starts: 10, pace: 10, rise: 10, climbs: 18, brims: [200, 300] };
const OVER = SURGE.starts + SURGE.source / SURGE.pace + SURGE.rise;

function drawn(part, time) {
  const calls = [];
  let origin = [0, 0];
  const context = {
    save: () => {},
    restore: () => {},
    scale: () => {},

    translate: (x, y) => {
      origin = [x, y];
    },

    drawImage: (_image, ...box) => {
      calls.push(box.length > 2 ? { x: box[4], y: box[5] } : { x: box[0], y: box[1], origin });
    },
  };
  const layer = { surge: { ...SURGE, part, line: 9 } };
  const image = { width: part === 'front' ? 40 : 384, height: 20 };
  drawSurge(context, { layer, image, top: 170, layout: { time, water: 178 } });

  return calls;
}

describe('a flood that breaks in at one place', () => {
  it('stands at its first level till its front is there, and at its last behind it', () => {
    expect(surgeDrop(SURGE, 100, 20)).toBe(SURGE.climbs);
    expect(surgeDrop(SURGE, 100, 30)).toBeCloseTo(0);
    expect(surgeDrop(SURGE, 100, 28)).toBeLessThan(2);
  });

  it('only sends its wave through a basin that is full already', () => {
    const drops = Array.from({ length: 30 }, (_, i) => surgeDrop(SURGE, 260, 10 + i));

    expect(Math.max(...drops)).toBeCloseTo(0);
    expect(Math.min(...drops)).toBe(-5);
    expect(drops[0]).toBeCloseTo(0);
    expect(drops.at(-1)).toBeCloseTo(0);
  });

  it('never climbs in one jump anywhere on the screen', () => {
    for (let x = 0; x < 384; x += 4) {
      const drops = Array.from({ length: 60 }, (_, i) => surgeDrop(SURGE, x, i));
      const steps = drops.slice(1).map((drop, i) => Math.abs(drop - drops[i]));

      expect(Math.max(...steps), `column ${x}`).toBeLessThanOrEqual(5);
    }
  });

  it('grows deep behind its front, with no upright edge in it', () => {
    for (let x = 0; x < 384; x += 4) {
      const depths = Array.from({ length: 60 }, (_, i) => surgeDepth(SURGE, x, i));
      const steps = depths.slice(1).map((depth, i) => depth - depths[i]);

      expect(depths[0]).toBe(0);
      expect(depths.at(-1)).toBe(1);
      expect(Math.max(...steps), `column ${x}`).toBeLessThan(0.5);
    }
  });

  it('goes over the wall of a full basin without an edge', () => {
    const [left, right] = SURGE.brims;
    const gaps = [left, right].flatMap((wall) =>
      Array.from({ length: 60 }, (_, time) =>
        Math.abs(surgeDepth(SURGE, wall - 4, time) - surgeDepth(SURGE, wall, time)),
      ),
    );

    expect(Math.max(...gaps)).toBeLessThan(0.2);
  });

  it('draws the flood behind its front and what it covers before it', () => {
    const behind = drawn('sheet', 15).map(({ x }) => x);
    const before = drawn('before', 15).map(({ x }) => x);

    expect(behind.every((x) => Math.abs(x - SURGE.source) < 50)).toBe(true);
    expect(behind.length + before.length).toBe(96);
    expect(drawn('sheet', 9)).toEqual([]);
    expect(drawn('sheet', OVER)).toEqual([{ x: 0, y: 170, origin: [0, 0] }]);
    expect(drawn('before', OVER)).toEqual([]);
  });

  it('runs its white front both ways and off the screen', () => {
    expect(drawn('front', 20).map(({ origin }) => origin[0])).toEqual([270, 130]);
    expect(drawn('front', 9)).toEqual([]);
    expect(drawn('front', 60)).toEqual([]);
  });
});
