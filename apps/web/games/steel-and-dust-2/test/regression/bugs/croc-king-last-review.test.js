import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { BOSS_BODIES } from '../../../src/data/enemies/boss-bodies.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { CROC_KING_MOVES } from '../../../src/data/enemies/moves/croc-king-moves.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { file, frameWidth, frameHeight, feetX, feetY, density, strips } = ENEMY_SPRITES.crocKing;
const sheet = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/enemies', file));
const perWorldPixel = RENDER_SCALE * density;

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

// his bands are a saturated gold; the tan of his belly and lit scales is as bright but far greyer
const isGold = ([red, green, blue]) => red > 170 && green > 110 && red - blue > 130;
// columns of gold this close together are one band
const GOLD_GAP = 4;

// the gold on his near front wrist, which stands where his feet do, is the biggest patch of gold he
// wears; the hind anklet and the glints on his claws are smaller
function frontBand(strip, frame) {
  const xs = cellSpots(strip, frame, isGold)
    .map(([x]) => x)
    .sort((left, right) => left - right);
  const patches = [];
  for (const x of xs) {
    const last = patches.at(-1);
    if (last && x - last.at(-1) <= GOLD_GAP) {
      last.push(x);
    } else {
      patches.push([x]);
    }
  }

  const band = patches.reduce((biggest, patch) =>
    patch.length > biggest.length ? patch : biggest,
  );

  return band.reduce((sum, x) => sum + x, 0) / band.length;
}

const outline = (strip, frame) => {
  const spots = cellSpots(strip, frame);
  const left = Math.min(...spots.map(([x]) => x));
  const top = Math.min(...spots.map(([, y]) => y));

  return spots.map(([x, y]) => `${x - left},${y - top}`).join(' ');
};

const frames = (strip) => Array.from({ length: strips[strip].frames }, (_, frame) => frame);

describe('the Crocodile King, as the last Fable review found him', () => {
  it('keeps his feet still through the whip, the flinch and the daze', () => {
    const standing = frontBand('idle', 0);
    for (const [strip, moving] of [
      ['tailWhip', frames('tailWhip')],
      ['hurt', [0, 1, 2]],
      ['dazed', frames('dazed')],
    ]) {
      for (const frame of moving) {
        expect(Math.abs(frontBand(strip, frame) - standing), `${strip} ${frame}`).toBeLessThan(2);
      }
    }
  });

  it('rises on his back off a knocked-out bounce, never upright for a frame', () => {
    const onBack = outline('ko', 4);
    for (const frame of [1, 2, 3]) {
      expect(outline('ko', frame), `ko ${frame}`).toBe(onBack);
    }
  });

  it("bites with his rush's open jaws, not under his chin", () => {
    const [, top] = CROC_KING_MOVES.jawsRush.hitbox;
    const ahead = feetX + CROC_KING_MOVES.jawsRush.hitbox[0] * perWorldPixel;
    for (const frame of [4, 5, 6, 7]) {
      const jaws = cellSpots('jawsRush', frame).filter(([x]) => x >= ahead);
      const highest = Math.min(...jaws.map(([, y]) => y));

      expect((highest - feetY) / perWorldPixel, `jawsRush ${frame}`).toBeGreaterThanOrEqual(top);
    }
  });

  it("strikes with the whole of his raised tail, its top inside the whip's box", () => {
    const [, top] = CROC_KING_MOVES.tailWhip.hitbox;
    for (const frame of [4, 5]) {
      const highest = Math.min(...cellSpots('tailWhip', frame).map(([, y]) => y));

      expect((highest - feetY) / perWorldPixel, `tailWhip ${frame}`).toBeGreaterThanOrEqual(top);
    }
  });

  it('stays whole on the screen with his body held to the arena, snout and tail tip', () => {
    const { halfWidth } = BOSS_BODIES.crocKing;
    for (const strip of Object.keys(strips)) {
      for (const frame of frames(strip)) {
        const xs = cellSpots(strip, frame).map(([x]) => x);
        const reach = Math.max(feetX - Math.min(...xs), Math.max(...xs) + 1 - feetX);

        expect(reach / perWorldPixel, `${strip} ${frame}`).toBeLessThanOrEqual(halfWidth);
      }
    }
  });
});
