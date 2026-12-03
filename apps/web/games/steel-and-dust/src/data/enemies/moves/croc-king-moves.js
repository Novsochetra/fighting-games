import { defineMove } from '../../moves/define-move.js';

// his jaws on the head he thrusts at the hero, at the snout's reach, as high as his rush lifts
// them open
const JAWS = [40, -39, 22, 39];
// the whip sweeps the whole arc his raised tail strikes through, as high as it stands at the strike
const TAIL = [-62, -51, 124, 51];
// his whole body rolling over: it strikes all along him, from his tail to his snout
const ROLLING = [-50, -24, 104, 24];
const ROLL_LOOP = [6, 9, 3];

// dazed he sags where he lies, the stars circling his head, far ahead of his feet
const dazed = (ticks) =>
  defineMove({
    name: 'Dazed',
    frames: [0, ticks, 1],
    damage: 0,
    hitbox: null,
    quiet: true,
    strip: 'dazed',
    loopFrames: [0, 5, 6],
    stars: { every: 16, ahead: 46, up: 30 },
    frameAt: [0, 6, 12, 18, 24, 30],
  });

// a death roll along the whole raft: it rolls until it meets the arena's edge, and `wallNext`
// names the move it turns into there; the raft's edge is no wall to smash, so he only skids round
const roll = ({ startup, forward, wallNext, frameAt }) => ({
  frames: [startup, 120, 16],
  damage: 16,
  hitbox: ROLLING,
  knockback: [4.4, -3.4],
  knockdown: true,
  sustain: true,
  forward,
  lane: 384,
  strip: 'deathRoll',
  bossUltimate: true,
  armor: true,
  loopFrames: ROLL_LOOP,
  wallNext,
  frameAt,
});

// the Crocodile King's own moves, each on the timeline of its strip (frameAt: the tick each frame
// starts on; loopFrames: the frames a rush or a roll loops through while it lasts)
export const CROC_KING_MOVES = {
  crocDazed: dazed(110),
  crocDazedLong: dazed(150),
  // he gapes and rushes the raft with his jaws wide, and is left dazed at its edge if he missed
  jawsRush: defineMove({
    name: 'Jaws Rush',
    frames: [40, 110, 16],
    damage: 15,
    hitbox: JAWS,
    knockback: [4.2, -3],
    knockdown: true,
    sustain: true,
    forward: 4.4,
    lane: 384,
    loopFrames: [4, 7, 4],
    wallNext: { move: 'crocDazed', onlyOnMiss: true, soft: true },
    frameAt: [0, 8, 16, 24, 40, 44, 48, 52, 150, 158],
  }),
  // a hero who jumps him is swatted out of the air by the tail he whips up and over his back, from
  // its tip to his snout
  tailWhip: defineMove({
    name: 'Tail Whip',
    frames: [20, 6, 22],
    damage: 13,
    hitbox: TAIL,
    knockback: [1.6, -6],
    launch: true,
    frameAt: [0, 5, 10, 16, 20, 26, 36, 44],
  }),
  deathRoll: defineMove({
    name: 'Death Roll',
    ...roll({
      startup: 72,
      forward: 4.4,
      wallNext: { move: 'deathRollBack', turn: true, soft: true },
      frameAt: [0, 8, 18, 30, 42, 54, 72, 75, 78, 81, 192, 200],
    }),
  }),
  deathRollBack: defineMove({
    name: 'Death Roll',
    continues: true,
    ...roll({
      startup: 14,
      forward: 5.2,
      wallNext: { move: 'deathRollLast', turn: true, soft: true },
      frameAt: [0, 0, 0, 0, 0, 0, 14, 17, 20, 23, 134, 142],
    }),
  }),
  deathRollLast: defineMove({
    name: 'Death Roll',
    continues: true,
    ...roll({
      startup: 14,
      forward: 6,
      wallNext: { move: 'crocDazedLong', soft: true },
      frameAt: [0, 0, 0, 0, 0, 0, 14, 17, 20, 23, 134, 142],
    }),
  }),
};
