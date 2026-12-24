import { sculptArm } from './arm.js';
import { sculptHelmet } from './helmet.js';
import { sculptLeg } from './leg.js';
import { sculptPack } from './pack.js';
import { Clay } from '../sculpt/clay.js';
import { shadeFolds } from '../sculpt/shade.js';
import { sculptTorso } from './torso.js';

const BLOCKS = [
  { at: [0, 1.675, 0], size: 0.245 },
  { at: [0, 1.24, 0], size: 0.17 },
  { at: [0, 0.95, 0], size: 0.16 },
  { at: [0, 1.22, -0.25], size: 0.15 },
  ...[-1, 1].flatMap((side) => [
    { at: [side * 0.3, 1.22, 0], size: 0.095 },
    { at: [side * 0.342, 0.98, 0], size: 0.085 },
    { at: [side * 0.122, 0.74, 0], size: 0.11 },
    { at: [side * 0.122, 0.38, 0], size: 0.105 },
    { at: [side * 0.126, 0.09, 0.05], size: 0.1 },
  ]),
];

export function sculptSuit() {
  const clay = new Clay();

  sculptTorso(clay);
  sculptPack(clay);
  sculptHelmet(clay);

  for (const side of [-1, 1]) {
    sculptLeg(clay, side);
    sculptArm(clay, side);
  }

  shadeFolds(clay.mesh, BLOCKS);

  return clay.mesh;
}

let kept = null;

// Made once, while the game loads: each landing makes a new astronaut, who wears the same suit.
export function readySuit() {
  kept ??= sculptSuit().geometry();

  return kept;
}

export const suitGeometry = () => readySuit().clone();
