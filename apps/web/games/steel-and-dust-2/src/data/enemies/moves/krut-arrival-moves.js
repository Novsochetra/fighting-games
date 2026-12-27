import { defineMove } from '../../moves/define-move.js';
import { beating } from './krut-timing.js';

// nobody reaches him until he is up on his stone and has looked the hero over
const met = (length, then, more) =>
  defineMove({
    name: 'Arrive',
    frames: [length, 1, 1],
    damage: 0,
    hitbox: null,
    quiet: true,
    calm: true,
    roams: true,
    callsNobody: true,
    noShadow: true,
    onHighPerch: true,
    asStone: [0, length + 3],
    vanish: [0, length + 3],
    then,
    ...more,
  });

// a tongue of his storm comes in over the roof, his eyes light in it, and one beat of his wings tears it: he drops onto
// the nearest of his stones, and the wind of it lays the grass flat (arrive.js)
export const KRUT_ARRIVAL_MOVES = {
  krutArrive: met(64, 'krutTear', { hidesInTongue: true, lightsAt: 26, flaps: true }),
  krutTear: met(15, 'krutDrop', {
    tears: true,
    strip: 'gale',
    legs: [{ from: 1, until: 15, to: 'near', above: 24 }],
    wingBeats: [5],
    gale: { strength: 0.02, ticks: 62 },
    frameAt: [0, 5, 9, 13],
  }),
  krutDrop: met(11, 'krutAlight', {
    strip: 'stoop',
    legs: [{ from: 0, until: 11, to: 'near', springs: true }],
    frameAt: [0, 3, 7],
  }),
  krutAlight: met(30, 'krutBehold', {
    strip: 'land',
    onStone: true,
    lands: 'hard',
    ...beating([0, 1, 2, 3, 2], 6, 32),
  }),
  krutBehold: met(70, null, {
    name: 'Behold',
    vanish: null,
    strip: 'perch',
    onStone: true,
    ...beating([0, 1, 2, 3], 13, 72),
  }),
};
