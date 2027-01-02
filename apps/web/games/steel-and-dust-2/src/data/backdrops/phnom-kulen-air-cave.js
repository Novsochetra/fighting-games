import { perchesOn } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const fx = (name) => `pk2-cave-${name}`;

const BATS = [fx('bat-up'), fx('bat-down')];
const [HANGING_BAT, FROG, FISH] = ['bat-hangs', 'frog', 'blind-fish'].map(fx);

// spray hangs over the water where the falls come down
export const FALLS_MIST = [{ kind: 'mist', y: 138, height: 34, drift: 0.1, strength: 1.2 }];

const ANIMALS = [
  {
    x: 264,
    foot: 49,
    frames: [HANGING_BAT],
    flees: { near: 60, frames: BATS, period: 6, vx: 2, vy: -0.35, ticks: 190 },
  },
  { x: 597, foot: 175, frames: [FROG] },
];

// pale and blind, to and fro over the floor of the pool
const FISHES = [
  {
    x: 540,
    foot: 196,
    frames: [FISH],
    alpha: 0.7,
    stalks: { from: 528, to: 622, speed: 0.22, rest: 130, frames: [FISH], period: 20 },
  },
];

// where a drop lets go of a stone over a floor or the water
const DRIPS = [
  [469, 80, 80],
  [528, 46, 138],
  [620, 120, 64],
  [114, 78, 98],
  [1044, 80, 96],
].map(([x, y, fall]) => ({ x: LEFT + x, y, fall }));

// the light of the falls, let in aslant at each of the cave's windows
const SHAFTS = [
  [20, 34],
  [350, 24],
  [500, 40],
  [690, 22],
  [1020, 30],
].map(([x, width]) => ({ x: LEFT + x, width }));

// the line that shines in the tunnel's wall
const SEAM = [{ x: LEFT + 922, y: 142, rx: 50, ry: 10, ink: 'amber', pulse: 260, alpha: 0.4 }];

export const CAVE_AIR = [
  { kind: 'bcPerch', plane: 'road', perches: perchesOn(LEFT, [...ANIMALS, ...FISHES]) },
  { kind: 'softLights', plane: 'wall', lights: SEAM },
  {
    ...{ kind: 'shafts', plane: 'back', world: true, slope: 0.3, shafts: SHAFTS },
    ...{ color: 'fallsLight', fade: [0.1, 0.02] },
  },
  {
    ...{ kind: 'trickle', plane: 'front', drift: 1, drops: true },
    ...{ color: 'drops', emitters: DRIPS },
  },
  { kind: 'bats', plane: 'back', frames: BATS, period: 900, y: 58, apart: 14 },
  {
    ...{ kind: 'motes', plane: 'front', color: 'fallsLight' },
    ...{ count: 12, drift: 0.95, top: 50, bottom: 180 },
  },
];

export const CAVE_FX = [...BATS, HANGING_BAT, FROG, FISH];
