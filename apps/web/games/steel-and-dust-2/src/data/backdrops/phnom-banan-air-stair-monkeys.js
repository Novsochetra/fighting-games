import { held } from './phnom-banan-air-kit.js';

// one macaque goes between the last flight's rail and the pavilion's roof beside it: it looks
// about on the one, eats on the other, and leaps over between them
const BEAT = 12;
const LEAP = 3;
const RAIL = [985, 87];
const ROOF = [910, 97];
// its painted poses: it sits, scratches its head, eats a banana
const SITS = 0;
const SCRATCHES = 1;
const EATS = 2;
const WATCHING = [...held(SITS, 8), ...held(SCRATCHES, 3), ...held(SITS, 7)];
const EATING = [...held(SITS, 2), ...held(EATS, 9), ...held(SITS, 5)];

const posing = (beats) => beats.flatMap((pose) => held(`dress/st-macaque-${pose}`, 2));
const gone = (beats) => held('air-off', beats);

const watching = posing(WATCHING);
const eating = posing(EATING);
const ROUND = (watching.length + eating.length + LEAP * 2) * BEAT;
const DOWN = watching.length * BEAT;
const UP = ROUND - LEAP * BEAT;

const HALF = 12;

const leap = (from, to, at) => ({
  frames: ['dress/st-macaque-leap'],
  flip: to[0] < from[0],
  path: {
    kind: 'leap',
    from: [from[0], from[1] - HALF],
    to: [to[0], to[1] - HALF],
    height: 26,
    ticks: LEAP * BEAT,
    every: ROUND,
    start: ROUND - at,
  },
});

const sitting = (beats, [x, foot]) => ({ frames: beats, period: BEAT, x, foot });

export const LEAPING_MACAQUE = {
  loops: [
    sitting([...watching, ...gone(LEAP * 2 + eating.length)], RAIL),
    sitting([...gone(watching.length + LEAP), ...eating, ...gone(LEAP)], ROOF),
  ],
  movers: [leap(RAIL, ROOF, DOWN), leap(ROOF, RAIL, UP)],
};
