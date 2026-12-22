import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';

const NUMBERS_EACH = 8;
const made = new Map();

const edgeSide = ([ax, ay], [bx, by], [x, y]) => (bx - ax) * (y - ay) - (by - ay) * (x - ax);

function fillTriangle(dots, size, corners) {
  const rows = corners.map(([, y]) => y);
  const columns = corners.map(([x]) => x);
  for (let y = Math.floor(Math.min(...rows)); y <= Math.max(...rows); y++) {
    for (let x = Math.floor(Math.min(...columns)); x <= Math.max(...columns); x++) {
      const spot = [x + 0.5, y + 0.5];
      const sides = corners.map((corner, i) => edgeSide(corner, corners[(i + 1) % 3], spot));
      const isInside = sides.every((side) => side >= 0) || sides.every((side) => side <= 0);
      if (isInside && x >= 0 && y >= 0 && x < size && y < size) {
        dots[y * size + x] = 1;
      }
    }
  }
}

function drawFromAbove(id, size) {
  const numbers = AIRCRAFT_MODELS[id].build();
  const dots = new Uint8Array(size * size);
  const reach = 10.6;
  const place = (at) => [
    ((numbers[at] / reach) * 0.5 + 0.5) * size,
    (0.5 - (numbers[at + 2] / reach) * 0.5) * size,
  ];

  for (let at = 0; at < numbers.length; at += NUMBERS_EACH * 3) {
    fillTriangle(dots, size, [place(at), place(at + NUMBERS_EACH), place(at + NUMBERS_EACH * 2)]);
  }

  return dots;
}

export function silhouetteOf(id, size) {
  const key = `${id}${size}`;
  if (!made.has(key)) {
    made.set(key, drawFromAbove(id, size));
  }

  return made.get(key);
}

export function drawSilhouette(pixels, id, { x, y, size, color, flip = false }) {
  const dots = silhouetteOf(id, size);
  for (let row = 0; row < size; row++) {
    for (let column = 0; column < size; column++) {
      if (dots[row * size + column]) {
        pixels.dot(x + column, y + (flip ? size - 1 - row : row), color);
      }
    }
  }
}
