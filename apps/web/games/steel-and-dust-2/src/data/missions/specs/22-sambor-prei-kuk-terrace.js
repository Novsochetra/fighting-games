import { colsFrom, groundOf } from './22-sambor-prei-kuk-kit.js';
import { TERRACE_DRESS } from './22-sambor-prei-kuk-terrace-dress.js';

const col = colsFrom(0);

// raised at both ends, where the hoist comes up and where the pavilion stands; the fight is on
// the flags between, each rise taken in two by a half step
const GROUND = [
  [0, 8],
  [7, 0],
  [16, 8],
];

export const LION_TERRACE = {
  boss: 'singha',
  // the two sleep either side of the gateway, clear of the hoist and of the door's steps, looking
  // out; the first wakes three seconds after the heroes come
  bossWaitsAt: 146,
  bossWakes: 180,
  pair: { plinths: [146, 226], rise: 24, faces: [-1, 1], perch: { at: 186, up: 72 } },
  // a leaning pier outside either of them, a shore wedged against its flank, to bring down on one
  // as it passes
  topples: [
    { at: 100, top: 8, length: 70, look: 'terracePier', shores: [{ at: 108 }] },
    { at: 272, top: 8, length: 70, look: 'terracePier', direction: -1, shores: [{ at: 264 }] },
  ],
  // below half health the fig tree's roots join in, in turn along the floor, where they have
  // already heaved the flags
  rootStrikes: [
    { at: 84, every: 660, first: 260 },
    { at: 238, every: 660, first: 480 },
    { at: 170, every: 660, first: 700 },
  ].map((strike) => ({ ...strike, turned: true, glow: 'amber', sprite: 'spLionRoot' })),
  label: 'Lion Terrace',
  scene: 'terrace',
  tiles: 'sp-terrace',
  ground: groundOf(col, GROUND, { end: 384 }),
  dress: TERRACE_DRESS,
};
