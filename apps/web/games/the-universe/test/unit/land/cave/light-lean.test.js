import { describe, expect, it } from 'vitest';
import { CHANNELS, TOWARD } from '../../../../src/land/cave/light-channels.js';
import { leanToLight } from '../../../../src/land/cave/light-lean.js';

const AXES = [
  [1, 0, 0],
  [0, 1, 0],
  [0, 0, 1],
];
const SIDE = 5;

function rowOf(skies) {
  const first = 2 * SIDE * SIDE + 2 * SIDE + 1;
  const index = new Int32Array(SIDE ** 3).fill(-1);
  const light = new Float32Array(skies.length * CHANNELS);
  const nodes = skies.map((sky, node) => {
    index[first + node] = node;
    light[node * CHANNELS] = sky;

    return { id: first + node, isAir: true };
  });

  return { air: { index, nodes, side: SIDE }, light };
}

const towardAt = (light, node) =>
  Array.from(light.subarray(node * CHANNELS + TOWARD, (node + 1) * CHANNELS));

describe('the way to the light', () => {
  const { air, light } = rowOf([0.1, 0.5, 0.9]);
  leanToLight(air, light, AXES);

  it('points to where it is brighter', () => {
    const [x, y, deep] = towardAt(light, 1);
    expect(x).toBeGreaterThan(0.9);
    expect([y, deep]).toEqual([0, 0]);
  });

  it('is told with how open the place is', () => {
    const open = [0, 1, 2].map((node) => towardAt(light, node)[3]);
    [1 / 6, 2 / 6, 1 / 6].forEach((share, node) => expect(open[node]).toBeCloseTo(share, 6));
  });

  it('points nowhere in an even light', () => {
    const even = rowOf([0.5, 0.5, 0.5]);
    leanToLight(even.air, even.light, AXES);
    expect(towardAt(even.light, 1).slice(0, 3)).toEqual([0, 0, 0]);
  });
});
