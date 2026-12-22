import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { file, frameWidth, frameHeight, strips } = ENEMY_SPRITES.crocKing;
const sheet = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/enemies', file));

function cellSpots(strip, frame, keep = () => true) {
  const left = frame * frameWidth;
  const top = strips[strip].row * frameHeight;
  const spots = [];
  for (let x = left; x < left + frameWidth; x++) {
    for (let y = top; y < top + frameHeight; y++) {
      if (sheet.alpha(x, y) > 0 && keep(sheet.rgb(x, y))) {
        spots.push([x - left, y - top]);
      }
    }
  }

  return spots;
}

// the frame's outline wherever it stands in its cell: one pose pushed about keeps one outline
function outline(strip, frame) {
  const spots = cellSpots(strip, frame);
  const left = Math.min(...spots.map(([x]) => x));
  const top = Math.min(...spots.map(([, y]) => y));

  return spots.map(([x, y]) => `${x - left},${y - top}`).join(' ');
}

const outlines = (strip, frames) => new Set(frames.map((frame) => outline(strip, frame))).size;
const isRim = ([red, green, blue]) => blue > 190 && green > 170 && red < 180;

describe("the Crocodile King's moves, as round 7 painted them", () => {
  it('carries the pale moonlit rim of his scutes in his bite, rush and tail whip as he stands', () => {
    for (const [strip, frame] of [
      ['idle', 0],
      ['attack', 4],
      ['jawsRush', 5],
      ['tailWhip', 4],
    ]) {
      expect(cellSpots(strip, frame, isRim).length, `${strip} ${frame}`).toBeGreaterThan(100);
    }
  });

  it('strides, whips, flinches and sags in poses of their own, not one pose pushed about', () => {
    expect(outlines('jawsRush', [4, 5, 6, 7])).toBe(4);
    expect(outlines('tailWhip', [1, 2, 4, 6])).toBe(4);
    expect(outlines('hurt', [0, 2, 3])).toBe(3);
    expect(outlines('dazed', [0, 1, 2])).toBe(3);
  });
});
