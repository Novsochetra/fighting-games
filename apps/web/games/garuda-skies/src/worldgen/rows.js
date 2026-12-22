import { COARSE_GRID, GRID } from '../config.js';

export const WRAP = GRID - 1;

export const coarseIndex = (x, y) =>
  (y & (COARSE_GRID - 1)) * COARSE_GRID + (x & (COARSE_GRID - 1));

// Strips arrive with `margin` extra rows above and below, so trees and slopes see past their edge.
export const rowReader = (rows, from, margin) => (x, y) =>
  rows[(y - from + margin) * GRID + (x & WRAP)];

export const gridReader = (rows) => (x, y) => rows[(y & WRAP) * GRID + (x & WRAP)];
