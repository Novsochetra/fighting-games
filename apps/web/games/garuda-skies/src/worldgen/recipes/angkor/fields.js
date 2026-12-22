import { TILE } from '../../../config.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';
import { farmland } from './places.js';

// Blocks of paddies lie a little askew. Both numbers are whole, so the pattern meets itself where
// the land repeats.
const LONG = 46;
const LEAN = 6;
const TURN = LONG * LONG + LEAN * LEAN;
const BLOCK = TILE / Math.sqrt(TURN);

const wrapKey = (key) => ((key % (TURN * 2)) + TURN * 2) % (TURN * 2);

export function pick(first, second, salt) {
  let bits = Math.imul(first + 1, 374761393) ^ Math.imul(second + salt * 131 + 1, 668265263);
  bits = Math.imul(bits ^ (bits >>> 13), 1274126177);

  return ((bits ^ (bits >>> 16)) >>> 0) / 4294967296;
}

export function isField(mapX, mapY) {
  const sure = farmland(mapX * TILE, mapY * TILE);
  if (sure < 0.06) {
    return false;
  }

  return sure + fractal(mapX, mapY, { period: 26, octaves: 2, salt: 317 }) * 0.9 > 0.34;
}

export function paddyAt(mapX, mapY) {
  const across = mapX * LONG + mapY * LEAN;
  const along = mapY * LONG - mapX * LEAN;
  const column = Math.floor(across);
  const row = Math.floor(along);
  const keyX = wrapKey(LONG * (2 * column + 1) - LEAN * (2 * row + 1));
  const keyY = wrapKey(LEAN * (2 * column + 1) + LONG * (2 * row + 1));

  const isTurned = pick(keyX, keyY, 1) > 0.5;
  const narrow = 3 + Math.floor(pick(keyX, keyY, 2) * 3);
  const deep = 2 + Math.floor(pick(keyX, keyY, 3) * 2);
  const placeX = (isTurned ? along - row : across - column) * narrow;
  const placeY = (isTurned ? across - column : along - row) * deep;
  const cellX = Math.floor(placeX);
  const cellY = Math.floor(placeY);

  const gapX = (0.5 - Math.abs(placeX - cellX - 0.5)) * (BLOCK / narrow);
  const gapY = (0.5 - Math.abs(placeY - cellY - 0.5)) * (BLOCK / deep);

  return { own: pick(keyX, keyY, 10 + cellX * 7 + cellY), bund: Math.min(gapX, gapY) };
}

// 0 where the rice stands young and green, 1 where a whole stretch of land is ripe.
export const ripeness = (mapX, mapY) =>
  smooth(-0.05, 0.4, fractal(mapX, mapY, { period: 9, octaves: 2, salt: 823 }));
