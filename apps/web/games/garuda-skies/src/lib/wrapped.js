import { TILE } from '../config.js';
import { wrap } from './scalar.js';

const shortest = (gap) => wrap(gap + TILE / 2, TILE) - TILE / 2;

// Two places on a land that repeats are as far apart as their nearest copies.
export const offsetBetween = (from, to) => [
  shortest(to[0] - from[0]),
  to[1] - from[1],
  shortest(to[2] - from[2]),
];
