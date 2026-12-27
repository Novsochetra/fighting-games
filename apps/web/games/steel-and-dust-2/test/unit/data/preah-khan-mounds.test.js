import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const mission = MISSIONS.find((one) => one.theme === 'preahKhan');
const { mounds, terrain, zones } = mission;
const WAVES = zones.flatMap(({ waves }) => waves.filter(({ earth }) => earth));
const STRETCHES = WAVES.flatMap(({ earth }) => earth);

const stripOf = (name) =>
  readPngAlpha(new URL(`../../../assets/sprites/fx/${name}.png`, import.meta.url));

// how far each frame's foot reaches from the middle of the mound
function reachOf(name) {
  const { frameWidth, frameHeight, frames, anchorX } = FX_SPRITES[name];
  const { alpha } = stripOf(name);
  const columns = Array.from({ length: frameWidth }, (_, x) => x);
  const foot = Array.from({ length: frames }, (_, frame) =>
    columns.filter((x) => alpha(frame * frameWidth + x, frameHeight - 1) > 0),
  );

  return Math.max(...foot.flat().map((x) => Math.abs(x - anchorX)));
}

// the pieces in the last picture of a strip, each by its first and last column, and the highest row of any
function lastPiecesOf(name) {
  const { frameWidth, frameHeight, frames } = FX_SPRITES[name];
  const { alpha } = stripOf(name);
  const rows = Array.from({ length: frameHeight }, (_, y) => y);
  const topOf = (x) => rows.find((y) => alpha((frames - 1) * frameWidth + x, y) > 0);
  const columns = Array.from({ length: frameWidth }, (_, x) => x).filter(
    (x) => topOf(x) !== undefined,
  );
  const starts = columns.filter((x) => !columns.includes(x - 1));
  const ends = columns.filter((x) => !columns.includes(x + 1));

  return {
    widths: starts.map((x, i) => ends[i] - x + 1),
    height: frameHeight - Math.min(...columns.map(topOf)),
  };
}

// Bug: two or three clods as large as a boot lay there to the last picture, and were gone all at once.
describe('the earth thrown open as a raider comes up', () => {
  it('has crumbled to small bits by its last picture', () => {
    const { widths, height } = lastPiecesOf(mounds.burst);

    expect(Math.max(...widths)).toBeLessThanOrEqual(6);
    expect(height).toBeLessThanOrEqual(5);
  });
});

// Bug: a mound as wide as the road's own went on to the first of the stones, and half of its foot hung in the air
describe('the earth the mounds of Preah Khan go through', () => {
  it('has room for the whole of a mound, wherever on its stretch it comes to a halt', () => {
    expect(reachOf(mounds.heap)).toBeLessThanOrEqual(mounds.half);
    for (const [from, to] of STRETCHES) {
      expect(to - from).toBeGreaterThan(2 * mounds.half);
    }
  });

  it('is level from one end to the other', () => {
    expect(STRETCHES.length).toBeGreaterThan(0);
    for (const [from, to] of STRETCHES) {
      const floors = Array.from({ length: to - from }, (_, i) => groundAt(terrain, from + i));

      expect(new Set(floors).size, `${from} to ${to}`).toBe(1);
    }
  });
});
