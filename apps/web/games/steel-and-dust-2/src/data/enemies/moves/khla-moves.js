import { defineMove } from '../../moves/define-move.js';

// out of sight on the ledge over the pool it waits this long before each dive, marking its spot
const DIVE = { markAt: 6, at: 40 };
const DIVE_FRAMES = [0, 48, 56, 64, 70, 78];
// the last dive leaves it crouched and panting on the stone, open to blows
const SPENT_FRAMES = [0, 48, 56, 64, 70, 128];

// it drops from the ledge onto the spot marked under the hero, landing paws first
const dive = ({ then, recovery, frameAt }) =>
  defineMove({
    name: 'Ledge Ambush',
    frames: [64, 8, recovery],
    damage: 14,
    hitbox: [-12, -30, 46, 30],
    knockback: [3.2, -3.6],
    knockdown: true,
    strip: 'dive',
    bossUltimate: true,
    continues: true,
    armor: true,
    quiet: true,
    vanish: [0, DIVE.at],
    ledge: [0, DIVE.at],
    skyDive: DIVE,
    landing: true,
    then,
    frameAt,
  });

// back up onto the ledge for the next dive
const rise = (then) =>
  defineMove({
    name: 'Ledge Ambush',
    frames: [24, 20, 1],
    damage: 0,
    hitbox: null,
    strip: 'leap',
    bossUltimate: true,
    continues: true,
    armor: true,
    quiet: true,
    springAt: 14,
    vanish: [32, 45],
    ledge: [32, 45],
    then,
    frameAt: [0, 6, 12, 16],
    frameOrder: [5, 6, 7, 8],
  });

// the Kulen Tiger's own moves, each on the timeline of its strip (frameAt: the tick each frame
// starts on; frameOrder: the strip's frame each step shows)
export const KHLA_MOVES = {
  // a paw struck far out in front of its muzzle, claws spread
  clawSwipe: defineMove({
    name: 'Claw Swipe',
    frames: [20, 5, 22],
    damage: 10,
    hitbox: [4, -28, 37, 28],
    knockback: [3.4, -1.6],
    strip: 'attack',
    frameAt: [0, 6, 12, 20, 25, 31, 37, 42],
  }),
  // it rears up on its hind legs and crashes both front paws down
  pawSlam: defineMove({
    name: 'Paw Slam',
    frames: [32, 6, 30],
    damage: 15,
    hitbox: [0, -30, 34, 30],
    knockback: [3, -4],
    knockdown: true,
    shockwave: true,
    strip: 'slam',
    quakes: [32],
    frameAt: [0, 6, 12, 20, 26, 32, 44, 56],
  }),
  // a crouch, its rump wiggling (1-4), then a leap onto the spot the hero stands on (5-9), marked
  // there till it lands (10) in a crouch (11)
  tigerPounce: defineMove({
    name: 'Pounce',
    frames: [72, 8, 30],
    damage: 14,
    hitbox: [-10, -30, 44, 30],
    knockback: [3, -3.6],
    knockdown: true,
    strip: 'pounce',
    leapAt: 42,
    landing: true,
    frameAt: [0, 6, 14, 22, 32, 42, 48, 54, 60, 66, 72, 84, 96],
  }),
  // it draws its head back (1-2) and roars (3-7): a hero standing on the ground near it is held
  // there, stunned, while one in the air or far off is not
  tigerRoar: defineMove({
    name: 'Roar',
    frames: [30, 40, 26],
    damage: 0,
    hitbox: null,
    armor: true,
    strip: 'roar',
    roar: { warnAt: 4, at: 30, reach: 150, stun: 70, rings: [30, 42, 54] },
    frameAt: [0, 8, 16, 26, 34, 44, 54, 66, 80],
  }),
  // its ultimate: it roars (0-3), crouches (4-6) and springs up out of sight onto a ledge (7-8),
  // then drops on the hero three times from above, each spot marked first
  ledgeLeap: defineMove({
    name: 'Ledge Ambush',
    frames: [90, 40, 1],
    damage: 0,
    hitbox: null,
    strip: 'leap',
    bossUltimate: true,
    armor: true,
    roar: { rings: [24, 36] },
    springAt: 84,
    vanish: [104, 131],
    ledge: [104, 131],
    then: 'ledgeDive',
    frameAt: [0, 10, 20, 34, 48, 60, 72, 82, 88],
  }),
  ledgeDive: dive({ then: 'ledgeRise', recovery: 14, frameAt: DIVE_FRAMES }),
  ledgeRise: rise('ledgeDive2'),
  ledgeDive2: dive({ then: 'ledgeRise2', recovery: 14, frameAt: DIVE_FRAMES }),
  ledgeRise2: rise('ledgeDive3'),
  ledgeDive3: dive({ recovery: 90, frameAt: SPENT_FRAMES }),
};
