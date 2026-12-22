import { defineMove } from '../../moves/define-move.js';

// the hook goes round his head on its rope (1, 2, 9 of `throw`), quicker and quicker, and flies
const WHIRL = {
  frameOrder: [0, 1, 2, 9, 1, 2, 9, 1, 2],
  frameAt: [0, 4, 9, 13, 17, 21, 24, 27, 30],
};
const THROWN_AT = 34;

const onWhirl = (frames, ticks) => ({
  strip: 'throw',
  frameOrder: [...WHIRL.frameOrder, ...frames],
  frameAt: [...WHIRL.frameAt, ...ticks],
});

// the raiders of Sambor Prei Kuk, each on the timeline of its strip
export const TEMPLE_MOVES = {
  // the Brick Hod draws a brick out of the basket on his back (1, 2), swings it over (3) and lets go
  // (4), three times running (sim/bosses/sambor-raider-cues.js)
  brickThrow: defineMove({
    name: 'Brick Volley',
    frames: [30, 40, 24],
    damage: 0,
    hitbox: null,
    bricks: [30, 48, 66],
    strip: 'attack',
    frameOrder: [0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 6, 0],
    frameAt: [0, 4, 13, 25, 30, 35, 39, 42, 46, 48, 53, 57, 60, 64, 66, 72, 80, 88],
  }),
  // the Fig Monkey rears up and bobs with a fig held to its chest (1, 2), twice over so it is seen
  // coming, and lets go with its arm out (3)
  figToss: defineMove({
    name: 'Fig Toss',
    frames: [36, 4, 26],
    damage: 0,
    hitbox: null,
    figs: [36],
    strip: 'attack',
    frameOrder: [0, 1, 2, 1, 2, 3, 4, 5, 6, 7, 8],
    frameAt: [0, 5, 12, 20, 27, 36, 40, 45, 51, 56, 61],
  }),
  // the Shore Man heaves his timber over his shoulder and brings it round in front of him
  beamSwing: defineMove({
    name: 'Timber Swing',
    frames: [28, 5, 28],
    damage: 13,
    hitbox: [0, -32, 28, 30],
    knockback: [4.2, -2.6],
    knockdown: true,
    forward: 1.6,
    strip: 'attack',
    frameAt: [0, 6, 13, 20, 28, 33, 41, 49, 57],
  }),
  // he levels it, digs in and runs at the hero with it
  ram: defineMove({
    name: 'Ram',
    frames: [28, 34, 26],
    damage: 12,
    hitbox: [4, -28, 21, 16],
    knockback: [4.4, -2.8],
    knockdown: true,
    sustain: true,
    forward: 3,
    lane: 120,
    frameAt: [0, 12, 28, 28, 28, 28, 28, 28, 62],
    loopFrames: [2, 7, 3],
  }),
  hookRake: defineMove({
    name: 'Hook Rake',
    frames: [17, 4, 22],
    damage: 8,
    hitbox: [4, -30, 20, 28],
    knockback: [2.6, -1],
    forward: 1.2,
    strip: 'attack',
    frameAt: [0, 3, 7, 12, 17, 21, 27, 33, 39],
  }),
  // his arm stays out while the hook flies (3); a hook that misses he coils in (5)
  ropeHook: defineMove({
    name: 'Grappling Hook',
    frames: [THROWN_AT, 90, 20],
    damage: 0,
    hitbox: null,
    lane: 220,
    hook: { chop: 'hookYank' },
    ...onWhirl([3, 5, 0], [THROWN_AT, 124, 136]),
  }),
  // a hooked hero is dragged in hand over hand (4, 5), let go as he draws the hook back (6) and
  // raked down (7)
  hookYank: defineMove({
    name: 'Grappling Hook',
    frames: [28, 4, 24],
    damage: 11,
    hitbox: [2, -30, 24, 28],
    knockback: [3.4, -2.8],
    knockdown: true,
    letGoAt: 18,
    strip: 'throw',
    frameOrder: [4, 5, 6, 7, 8, 0],
    frameAt: [0, 8, 18, 28, 34, 48],
  }),
  // the hook goes up to brick hanging loose (10) and he throws his weight on the rope (4, 5); what
  // happens on the way is in hazards/block-hook.js
  ropeTug: defineMove({
    name: 'Pull Down',
    frames: [THROWN_AT, 66, 14],
    damage: 0,
    hitbox: null,
    tug: { pullAt: 74, freeAt: 86 },
    ...onWhirl([10, 4, 5, 0], [THROWN_AT, 74, 80, 100]),
  }),
};
