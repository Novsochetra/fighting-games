import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import {
  FALSE_NAGA_BOSS,
  FALSE_NAGA_LIES,
  FALSE_NAGA_POINTS,
} from '../../../src/data/enemies/false-naga-sheet.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { file, strips } = ENEMY_SPRITES.falseNaga;
const { frameWidth, frameHeight, feetX, feetY } = FALSE_NAGA_BOSS;
const sheet = readPngAlpha(new URL(`../../../assets/sprites/enemies/${file}`, import.meta.url));

// sheet pixels to a world pixel: its points are the world's
const FINE = 2;
const COIL_UNDER_ITS_ROW = 21;
const COIL_HALF = 29;

const POSES = {
  blades: ['slap', 4],
  headAtRest: ['rest', 2],
  vents: ['rest', 2],
  steams: ['rest', 2],
  headAtEnd: ['end', 5],
  sheds: ['rise', 4],
};

function isPainted(strip, frame, { ahead, up }) {
  const x = feetX + ahead * FINE;
  const y = feetY - up * FINE;

  return sheet.alpha(frame * frameWidth + x, strips[strip].row * frameHeight + y) > 0;
}

function isPaintedNear(strip, frame, { ahead, up }) {
  const steps = [-1, -0.5, 0, 0.5, 1];

  return steps.some((right) =>
    steps.some((over) => isPainted(strip, frame, { ahead: ahead + right, up: up + over })),
  );
}

const JAWS_APART = 11;

function isBetweenJaws(strip, frame, { ahead, up }) {
  const isWithin = (side) =>
    Array.from({ length: JAWS_APART }, (_, step) => up + side * (step + 1)).some((height) =>
      isPaintedNear(strip, frame, { ahead: ahead - 1, up: height }),
    );

  return isWithin(1) && isWithin(-1) && !isPainted(strip, frame, { ahead, up });
}

// dead it is raised with its coil, for its head to lie on the stones
const LIES = FALSE_NAGA_LIES.frames.map((frame) => `${FALSE_NAGA_LIES.strip} ${frame}`);

const coiledFrames = Object.entries(strips)
  .filter(([name]) => name !== 'leap')
  .flatMap(([name, { frames }]) => Array.from({ length: frames }, (_, frame) => [name, frame]))
  .filter(([name, frame]) => !LIES.includes(`${name} ${frame}`));

describe('the sheet of the False Naga', () => {
  it('keeps its coil in one place from drawing to drawing', () => {
    for (const [name, frame] of coiledFrames) {
      const isAt = (ahead, up) => isPaintedNear(name, frame, { ahead, up });
      expect(isAt(0, -COIL_UNDER_ITS_ROW), `${name} ${frame} foot`).toBe(true);
      expect(isAt(0, -COIL_UNDER_ITS_ROW - 3), `${name} ${frame} under its foot`).toBe(false);
      expect(isAt(COIL_HALF - 2, -10), `${name} ${frame} front`).toBe(true);
      expect(isAt(2 - COIL_HALF, -10), `${name} ${frame} back`).toBe(true);
    }
  });

  it('has what leaves or strikes on the painted machine', () => {
    for (const [name, [strip, frame]] of Object.entries(POSES)) {
      for (const point of [FALSE_NAGA_POINTS[name]].flat()) {
        expect(isPaintedNear(strip, frame, point), `${name} ${JSON.stringify(point)}`).toBe(true);
      }
    }
  });

  it('spits and bites between its open jaws', () => {
    expect(isBetweenJaws('bolts', 4, FALSE_NAGA_POINTS.spits)).toBe(true);
    expect(isBetweenJaws('bite', 2, FALSE_NAGA_POINTS.bite)).toBe(true);
  });
});
