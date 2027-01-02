import { expect, it } from 'vitest';
import { STACKS } from '../../../src/data/enemies/siege-brute-beats.js';
import { TA_PROHM_SHEETS } from '../../../src/data/enemies/ta-prohm-sheets.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { file, frameWidth, frameHeight, feetX, feetY, strips } = TA_PROHM_SHEETS.siegeBrute;
const sheet = readPngAlpha(new URL(`../../../assets/sprites/enemies/${file}`, import.meta.url));
const WIDE = 14;

function paintedAt({ row, ahead, from, to }) {
  const x = feetX - ahead;
  let painted = 0;
  for (let y = feetY - to; y < feetY - from; y++) {
    for (let side = -WIDE; side <= WIDE; side++) {
      painted += sheet.alpha(x + side, row * frameHeight + y) ? 1 : 0;
    }
  }

  return painted;
}

// Bug: as he bent down to run, the fire of his stacks hung in the air over and behind them
it.each(Object.entries(STACKS))(
  'fire leaves the ends of his stacks in %s',
  (pose, { ahead, up }) => {
    const { row } = strips[pose];
    expect(feetX - ahead).toBeLessThan(frameWidth);
    expect(paintedAt({ row, ahead, from: up - 8, to: up })).toBeGreaterThan(40);
    expect(paintedAt({ row, ahead, from: up + 9, to: up + 20 })).toBe(0);
  },
);
