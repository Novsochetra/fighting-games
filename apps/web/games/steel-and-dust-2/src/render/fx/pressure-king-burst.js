import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { findLast } from '../../lib/lists.js';
import { drawFxFrame } from './fx-sheets.js';

// the tick each frame of the painted blast begins on, its fire at its widest while it strikes
const BEGINS = [
  { frame: 1, from: 0 },
  { frame: 2, from: 2 },
  { frame: 3, from: 7 },
  { frame: 4, from: 10 },
  { frame: 5, from: 13 },
  { frame: 6, from: 16 },
];
// how high over the floor the middle of the blast is, so its foot stands on it
const MIDDLE = 16;

export const blastFrame = (since) => findLast(BEGINS, ({ from }) => since >= from).frame;

// a burst on the dock, no wider than it strikes
export function drawKingBurst(painter, { to: { x, floor }, time, lasts, fuse }, sheets) {
  drawFxFrame(painter, sheets, {
    ...{ name: 'falseNagaFlash', frame: blastFrame(time - lasts - fuse) },
    ...{ x: Math.round(x), y: floor - MIDDLE, scale: WORLD_SIZE },
  });
}
