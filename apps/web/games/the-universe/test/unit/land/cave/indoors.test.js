import { describe, expect, it } from 'vitest';
import { bodyLight, easeLight, lightOn, shadeOf } from '../../../../src/land/cave/indoors.js';
import { CHANNELS } from '../../../../src/land/cave/light-channels.js';

describe('the light on a body that walks in', () => {
  it('goes over bit by bit', () => {
    const outside = { sky: 1, sun: 1, glow: [0, 0, 0] };
    const inside = { sky: 0, sun: 0, glow: [0, 1, 2] };
    expect(easeLight(outside, inside, 0.5)).toEqual({ sky: 0.5, sun: 0.5, glow: [0, 0.5, 1] });
    expect(easeLight(outside, inside, 1)).toEqual(inside);
  });

  it('is the plain light of day outside, and never black inside', () => {
    expect(bodyLight({ sky: 1, sun: 1, glow: [0, 0, 0] })).toEqual({
      sun: 1,
      sky: 1,
      inner: [0, 0, 0],
    });
    const { sun, sky, inner } = bodyLight({ sky: 0, sun: 0, glow: [0, 0, 0] });
    expect(sun).toBe(0);
    expect(Math.min(sky, ...inner)).toBeGreaterThan(0);
  });

  it('takes the tint of the cave, but a paler one', () => {
    const [red, green] = bodyLight({ sky: 1, sun: 0, glow: [0, 1, 0] }).inner;
    expect(green).toBeGreaterThan(red);
    expect(red).toBeGreaterThan(0);
  });

  it('is shade only where neither sky nor sun comes in', () => {
    expect(shadeOf({ sky: 0.2, sun: 0.9 })).toBeCloseTo(0.1, 9);
    expect(shadeOf({ sky: 0, sun: 0 })).toBe(1);
  });
});

describe('the sun in a cave', () => {
  const HOLE = { kind: 'sky', at: [0, 20, 0], out: [0, 1, 0], wide: 4 };
  const light = new Float32Array(CHANNELS);
  light.set([0.5, 0, 0, 0, 1]);
  const lit = { side: 40, half: 20, index: new Int32Array(40 ** 3), light };
  const cave = { lit, grid: { from: (at) => at }, plan: { openings: [HOLE] } };
  const caves = { isInside: () => true, caveAt: () => cave };
  const NOON = [0, 1, 0];

  it('falls only on the spot under the hole', () => {
    expect(lightOn(caves, [0, 0, 0], NOON).sun).toBeCloseTo(1, 6);
    expect(lightOn(caves, [10, 0, 0], NOON).sun).toBe(0);
  });

  it('is gone at night, when the sky still is not black', () => {
    const { sun, sky } = lightOn(caves, [0, 0, 0], [0, -1, 0]);
    expect(sun).toBe(0);
    expect(sky).toBeGreaterThan(0.5);
  });
});
