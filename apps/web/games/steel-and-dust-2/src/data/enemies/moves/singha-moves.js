import { defineMove } from '../../moves/define-move.js';

const PAW = { damage: 11, hitbox: [6, -24, 22, 24], knockback: [3.2, -1.6], strip: 'attack' };
const SLAM = {
  damage: 15,
  hitbox: [2, -28, 23, 28],
  knockback: [3, -4],
  knockdown: true,
  strip: 'slam',
};

export const lionRoar = (spec) =>
  defineMove({
    name: 'Lion Roar',
    frames: [42, 30, 28],
    damage: 0,
    hitbox: null,
    armor: true,
    strip: 'roar',
    lane: 190,
    laneBothWays: true,
    roarWaves: [42],
    roar: { warnAt: 6, rings: [42, 52, 62] },
    frameAt: [0, 10, 24, 40, 46, 52, 60, 68, 80],
    ...spec,
  });

// the moves each of the two lions picks for itself (boss-kits/singha.js), each on the timeline of
// its strip; what they do together is in pair-moves.js
export const SINGHA_MOVES = {
  lionPaw: defineMove({
    name: 'Stone Paw',
    frames: [22, 5, 24],
    ...PAW,
    frameAt: [0, 7, 14, 22, 27, 33, 39, 45],
  }),
  lionSlam: defineMove({
    name: 'Temple Slam',
    frames: [34, 6, 30],
    ...SLAM,
    quakes: [34],
    frameAt: [0, 7, 14, 22, 28, 34, 46, 58],
  }),
  // below half health the slam wakes the fig tree's roots under the flags
  lionRoots: defineMove({
    name: 'Root Slam',
    frames: [34, 30, 26],
    ...SLAM,
    roots: { count: 4, gap: 30, every: 6, bothWays: true, underHero: 40 },
    lane: 'roots',
    laneBothWays: true,
    frameAt: [0, 7, 14, 22, 28, 34, 56, 76],
  }),
  lionPounce: defineMove({
    name: 'Stone Pounce',
    frames: [72, 8, 34],
    damage: 14,
    hitbox: [-10, -26, 37, 26],
    knockback: [3, -3.6],
    knockdown: true,
    strip: 'pounce',
    leapAt: 42,
    landing: true,
    frameAt: [0, 10, 20, 30, 40, 46, 53, 60, 66, 72, 82, 98],
  }),
  lionRoar: lionRoar({}),
  lionWakeRoar: lionRoar({
    name: 'Waking Roar',
    frames: [56, 84, 30],
    roarWaves: [56, 116],
    roar: { warnAt: 8, rings: [56, 68, 80, 116, 128] },
    frameAt: [0, 14, 32, 54, 64, 76, 116, 128, 148],
  }),
  // up to the gateway's lintel, where it waits over the hero before it drops
  lionPerch: defineMove({
    name: 'Watcher',
    frames: [14, 106, 1],
    damage: 0,
    hitbox: null,
    strip: 'pounce',
    flight: { span: [14, 44], arc: 30, goal: 'perch' },
    perched: [44, 121],
    waitsAt: 100,
    then: 'lionDrop',
    frameAt: [0, 4, 8, 11, 14, 20, 27, 33, 38, 44, 52, 62],
  }),
  lionDrop: defineMove({
    name: 'Lintel Drop',
    frames: [56, 8, 34],
    damage: 15,
    hitbox: [-14, -28, 34, 28],
    knockback: [3.2, -3.6],
    knockdown: true,
    quiet: true,
    perched: [0, 34],
    skyDive: { markAt: 4, at: 34, fromHere: true },
    landing: true,
    strip: 'dive',
    frameAt: [0, 10, 34, 40, 47, 56, 66, 84],
    frameOrder: [5, 4, 0, 1, 2, 3, 4, 5],
  }),
  // both gather for the trial of the stair: roar and leap three times over (pair-orders.js)
  lionTrial: defineMove({
    name: 'Trial of the Stair',
    frames: [72, 20, 1],
    damage: 0,
    hitbox: null,
    armor: true,
    bossUltimate: true,
    strip: 'roar',
    roar: { rings: [20, 40, 72, 84] },
    pairTrial: true,
    frameAt: [0, 8, 16, 24, 34, 46, 58, 70, 86],
  }),
};
