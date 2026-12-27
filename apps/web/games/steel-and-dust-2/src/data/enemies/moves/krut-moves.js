import { defineMove } from '../../moves/define-move.js';
import { KRUT_ARRIVAL_MOVES } from './krut-arrival-moves.js';
import { KRUT_KNEE_MOVES } from './krut-knee-moves.js';
import { KRUT_PERCH_MOVES } from './krut-perch-moves.js';
import { KRUT_STOOP_MOVES } from './krut-stoop-moves.js';
import { KRUT_STORM_MOVES } from './krut-storm-moves.js';
import { KRUT_TEMPEST_MOVES } from './krut-tempest-moves.js';
import { beating } from './krut-timing.js';

// Krut's own moves, on the strips of his sheet. He places himself in them (`legs`: from one tick until
// another he flies to a place, at a `rise` over the floor there), so they may take him off the screen
// (`roams`); src/sim/bosses/krut/ plays them. frameAt is the tick each frame starts on and frameOrder
// the strip's frame each step shows
export const KRUT_MOVES = {
  // he dips to the hero's height as his wing draws back, and it swings across them
  krutBuffet: defineMove({
    name: 'Wing Blow',
    frames: [30, 6, 34],
    damage: 11,
    hitbox: [0, -58, 48, 58],
    knockback: [3.4, -1.8],
    armor: true,
    strip: 'attack',
    marks: 'wind',
    strokeAt: 29,
    legs: [
      { from: 0, until: 22, to: 'here', rise: 5 },
      { from: 48, until: 70, to: 'here', rise: 30 },
    ],
    wingLightAt: 14,
    wingBeats: [30],
    frameAt: [0, 9, 20, 29, 33, 50],
  }),
  // his shadow runs the whole floor first, then he comes along it talons first: jump him, or stand
  // behind a stone
  krutSwoop: defineMove({
    name: 'Swoop',
    frames: [62, 54, 30],
    damage: 13,
    hitbox: [-6, -20, 24, 20],
    knockback: [3.6, -3.4],
    knockdown: true,
    armor: true,
    roams: true,
    strip: 'swoop',
    legs: [
      { from: 0, until: 26, to: 'end', rise: 36 },
      { from: 48, until: 62, to: 'here', rise: 3 },
      { from: 116, until: 144, to: 'inside', rise: 34 },
    ],
    pass: { ticks: 54, shadowAt: 22 },
    wingBeats: [4, 120],
    frameAt: [0, 44, 60, 68, 76, 84, 92, 100, 114],
    frameOrder: [3, 0, 1, 2, 1, 2, 1, 2, 3],
  }),
  // he rears back at the far end, wings high, while the wind is seen coming ...
  krutRear: defineMove({
    name: 'Wing Storm',
    frames: [50, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    roams: true,
    strip: 'windup',
    legs: [{ from: 0, until: 30, to: 'end', inside: 72, rise: 24 }],
    gale: { strength: 0.54, ticks: 176, warn: 50 },
    wingBeats: [6, 28],
    then: 'krutGale',
    frameAt: [0, 14, 32],
  }),
  // ... and beats them: a gale away from him, and two dust devils to walk the floor
  krutGale: defineMove({
    name: 'Wing Storm',
    frames: [4, 172, 24],
    damage: 0,
    hitbox: null,
    continues: true,
    quiet: true,
    calm: true,
    devils: 2,
    devilLook: 'bedDevil',
    devilsTogether: true,
    devilsInSight: true,
    beatsDown: true,
    strip: 'gale',
    wingBeats: [2, 18, 34, 50, 66, 82, 98, 114, 130, 146, 162],
    ...beating([0, 1, 2, 3], 4, 200),
  }),
  // a wing draws back with light along its edge, and three great feathers come down in a fan
  krutFeathers: defineMove({
    name: 'Feather Blades',
    frames: [44, 4, 30],
    damage: 0,
    hitbox: null,
    roams: true,
    strip: 'attack',
    legs: [{ from: 0, until: 30, to: 'apart', rise: 36 }],
    wingLightAt: 24,
    feathersAt: 44,
    wingBeats: [4],
    frameAt: [0, 14, 30, 44, 49, 62],
  }),
  ...KRUT_KNEE_MOVES,
  ...KRUT_STOOP_MOVES,
  ...KRUT_TEMPEST_MOVES,
  ...KRUT_ARRIVAL_MOVES,
  ...KRUT_PERCH_MOVES,
  ...KRUT_STORM_MOVES,
};
