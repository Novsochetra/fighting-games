import { TAU } from '../lib/scalar.js';

export const round = ({ x = 0, y = 0, z, radius, sides = 8, tall = 1 }) =>
  Array.from({ length: sides }, (_, i) => {
    const angle = ((i + 0.5) / sides) * TAU;

    return [x + Math.cos(angle) * radius, y + Math.sin(angle) * radius * tall, z];
  });

export const hull = (place, wide, top, low) =>
  [
    [wide, top * 0.35],
    [wide * 0.55, top],
    [-wide * 0.55, top],
    [-wide, top * 0.35],
    [-wide * 0.9, low * 0.5],
    [-wide * 0.45, low],
    [wide * 0.45, low],
    [wide * 0.9, low * 0.5],
  ].map(([x, y]) => [x, y, place]);

export const mirrored = (outline, side) => outline.map(([x, y, deep]) => [x * side, y, deep]);

export const level = (y, radius, sides, turn = 0) =>
  Array.from({ length: sides }, (_, i) => {
    const angle = (i / sides) * TAU + turn;

    return [Math.cos(angle) * radius, y, Math.sin(angle) * radius];
  });

export const square = (y, wide, deep = wide) => [
  [wide, y, deep],
  [-wide, y, deep],
  [-wide, y, -deep],
  [wide, y, -deep],
];
