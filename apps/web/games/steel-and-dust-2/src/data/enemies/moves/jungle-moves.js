import { defineMove } from '../../moves/define-move.js';

const SWING_UP = { frontArm: 2.8, frontForearm: 3, weaponAngle: 2.9, torso: -1.75 };
const SWING_DOWN = { frontArm: 0.1, frontForearm: 0.1, weaponAngle: 0.15, torso: -1.2 };
const HEAVE_UP = { frontArm: -2.5, frontForearm: -2.8, torso: -1.85 };
const HEAVE_OUT = { frontArm: 0.3, frontForearm: 0.1, torso: -1.3, frontFoot: 6 };

// the Phnom Kulen raiders' own moves
export const JUNGLE_MOVES = {
  // the Vine Raider raises the machete over his shoulder and hacks it down in front of him
  chop: defineMove({
    name: 'Machete Chop',
    frames: [16, 4, 22],
    damage: 8,
    hitbox: [4, -30, 18, 26],
    knockback: [2.6, -1],
    forward: 1.2,
    windup: SWING_UP,
    strike: { ...SWING_DOWN, frontFoot: 8 },
  }),
  // the Boulder Thrower lifts a rock off the road, heaves it over his head and hurls it, holding
  // the throw a moment (sim/bosses/kulen-cues.js)
  heave: defineMove({
    name: 'Boulder Heave',
    frames: [40, 10, 20],
    damage: 0,
    hitbox: null,
    heave: true,
    windup: HEAVE_UP,
    strike: HEAVE_OUT,
  }),
  // the Thief Monkey snatches a piece of loot off the road and sits up clutching it
  steal: defineMove({
    name: 'Snatch',
    frames: [10, 4, 18],
    damage: 0,
    hitbox: null,
    steal: true,
    strip: 'steal',
    frameAt: [0, 4, 10, 16, 22],
  }),
};
