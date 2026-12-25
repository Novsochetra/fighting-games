import { add, cross, unit } from './vectors.js';
import { patch } from './shapes.js';

export function board({ at, facing = [0, 0, 1], up = [0, 1, 0] }) {
  const out = unit(facing);
  const right = unit(cross(up, out));
  const above = cross(out, right);

  return {
    at: (x, y) => add(add(at, right, x), above, y),
    core: (x, y) => add(add(add(at, right, x), above, y), out, -1),
  };
}

export function box(width, height, corner = 0.01) {
  const [x, y] = [width / 2, height / 2];

  return [
    [x - corner, -y],
    [x, -y + corner],
    [x, y - corner],
    [x - corner, y],
    [-x + corner, y],
    [-x, y - corner],
    [-x, -y + corner],
    [-x + corner, -y],
  ];
}

export const round = (radius, sides = 20) =>
  Array.from({ length: sides }, (_, i) => {
    const angle = (i / sides) * Math.PI * 2;

    return [Math.cos(angle) * radius, Math.sin(angle) * radius];
  });

export const moved = (outline, x, y) => outline.map(([across, up]) => [across + x, up + y]);

export const plate = (clay, place, outline, { depth, bevel = 0.006, dome = 0 }) =>
  patch(clay, place, outline, { rise: depth, bevel, rings: 1, dome, pieces: 1 });
