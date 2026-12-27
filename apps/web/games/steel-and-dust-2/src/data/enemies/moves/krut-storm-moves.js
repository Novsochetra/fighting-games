import { defineMove } from '../../moves/define-move.js';
import { beating } from './krut-timing.js';

// gone into the dust, where nothing finds him: he takes one end of it or the other, and his eyes
// kindle there before he comes out
const hidden = (then) =>
  defineMove({
    name: 'Out of the Storm',
    frames: [70, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    quiet: true,
    continues: true,
    roams: true,
    asStone: [0, 73],
    vanish: [0, 73],
    hides: 0,
    eyes: { at: 14, ticks: 62 },
    callsNobody: true,
    flaps: true,
    then,
  });

// a pass from one end of the storm into the other
const pass = (then) =>
  defineMove({
    name: 'Out of the Storm',
    frames: [4, 78, 1],
    damage: 13,
    hitbox: [-6, -20, 24, 20],
    knockback: [3.6, -3.4],
    knockdown: true,
    quiet: true,
    continues: true,
    armor: true,
    roams: true,
    strip: 'swoop',
    pass: { ticks: 78, through: true },
    callsNobody: true,
    then,
    ...beating([1, 2], 5, 83),
    frameOrder: [0, ...beating([1, 2], 5, 83).frameOrder.slice(2), 3],
  });

export const KRUT_STORM_MOVES = {
  // below half health the dust rolls in over the ends and he flies into it
  krutIntoStorm: defineMove({
    name: 'Into the Storm',
    frames: [46, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    armor: true,
    roams: true,
    asStone: [34, 49],
    vanish: [34, 49],
    dust: { ticks: 430 },
    callsNobody: true,
    legs: [{ from: 0, until: 46, to: 'outside', rise: 36, faces: 'way' }],
    flaps: true,
    wingBeats: [2, 24],
    then: 'krutInStorm',
  }),
  krutInStorm: hidden('krutStormSwoop'),
  krutStormSwoop: pass('krutInStorm2'),
  krutInStorm2: hidden('krutStormSwoop2'),
  krutStormSwoop2: pass('krutOutOfStorm'),
  krutOutOfStorm: defineMove({
    name: 'Out of the Storm',
    frames: [50, 1, 1],
    damage: 0,
    hitbox: null,
    calm: true,
    armor: true,
    quiet: true,
    continues: true,
    roams: true,
    legs: [{ from: 0, until: 50, to: 'inside', rise: 32 }],
    flaps: true,
    wingBeats: [2, 18, 34],
  }),
};
