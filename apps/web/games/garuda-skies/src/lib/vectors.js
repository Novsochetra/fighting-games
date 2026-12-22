import { mix } from './scalar.js';

export const add = (first, second) => [
  first[0] + second[0],
  first[1] + second[1],
  first[2] + second[2],
];

export const subtract = (first, second) => [
  first[0] - second[0],
  first[1] - second[1],
  first[2] - second[2],
];

export const scale = (vector, amount) => [
  vector[0] * amount,
  vector[1] * amount,
  vector[2] * amount,
];

export const dot = (first, second) =>
  first[0] * second[0] + first[1] * second[1] + first[2] * second[2];

export const cross = (first, second) => [
  first[1] * second[2] - first[2] * second[1],
  first[2] * second[0] - first[0] * second[2],
  first[0] * second[1] - first[1] * second[0],
];

export const lengthOf = (vector) => Math.hypot(vector[0], vector[1], vector[2]);
export const normalize = (vector) => scale(vector, 1 / (lengthOf(vector) || 1));

export const blendVectors = (from, to, amount) => from.map((value, i) => mix(value, to[i], amount));
