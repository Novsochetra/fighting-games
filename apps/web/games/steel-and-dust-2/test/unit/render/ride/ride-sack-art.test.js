import { describe, expect, it } from 'vitest';
import { drawSack } from '../../../../src/render/ride/ride-sack-art.js';
import { SACK } from '../../../../src/sim/stage/ride-sack.js';

const FLOOR = 140;
const image = { width: 20, height: 153 };

// where the sack's picture is laid `time` ticks after its warning began: its first row and its height
function sackAt(time) {
  const laid = [];
  const context = {
    drawImage: (_, ...at) => laid.push({ y: at[5], tall: at[7] }),
    fillRect: () => {},
  };
  const painter = { context };
  ['alpha', 'use', 'rect'].forEach((name) => (painter[name] = () => painter));

  const ride = { sack: { time, x: 50 }, to: { floor: FLOOR } };
  drawSack(painter, { ride, art: { sack: { ready: true, image } }, colors: {} });

  return laid[0];
}

describe('the sack over the deck', () => {
  it('is seen hanging there all through its warning, then falls to the planks', () => {
    const footAt = (time) => sackAt(time).y + sackAt(time).tall;
    const hangs = footAt(SACK.warn - 1);

    expect(hangs).toBeLessThan(FLOOR - 60);
    expect(footAt(20)).toBe(hangs);
    expect(footAt(SACK.warn + SACK.fall / 2)).toBeGreaterThan(hangs);
    expect(footAt(SACK.warn + SACK.fall)).toBe(FLOOR);
  });

  it('hangs on its rope, falls without it, and lies without its sling', () => {
    const tall = [SACK.warn - 1, SACK.warn, SACK.warn + SACK.fall].map((time) => sackAt(time).tall);

    expect(tall).toEqual([153, 33, 21]);
  });
});
