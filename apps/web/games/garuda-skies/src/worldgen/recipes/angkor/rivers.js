import { GRID, TILE } from '../../../config.js';
import { fractal } from '../../noise.js';
import { gapTo } from './places.js';

// Each river runs the whole tile from north to south; its line is drawn once, a point every 6 m.
const COURSES = [
  { middle: 4520, sway: 780, bends: 420, salt: 41 },
  { middle: 9900, sway: 640, bends: 420, salt: 87 },
];
const HALF_WIDTH = 34;

function drawCourse({ middle, sway, bends, salt }) {
  const line = new Float64Array(GRID);
  for (let i = 0; i < GRID; i++) {
    const drift = fractal(0.31, i / GRID, { period: 7, octaves: 2, salt }) * sway;
    const bend = fractal(0.31, i / GRID, { period: 19, octaves: 2, salt: salt + 9 }) * bends;
    line[i] = middle + drift + bend;
  }

  return line;
}

const LINES = COURSES.map(drawCourse);

const lineAt = (line, row) => line[row & (GRID - 1)];

export function riverGap(x, deep) {
  const row = Math.floor((deep / TILE) * GRID + 0.5);
  let nearest = Infinity;

  for (const line of LINES) {
    const middle = lineAt(line, row);
    const lean = (lineAt(line, row + 3) - lineAt(line, row - 3)) / 36;
    const gap = Math.abs(gapTo(x, middle)) / Math.sqrt(1 + lean * lean);
    nearest = Math.min(nearest, gap);
  }

  return nearest - HALF_WIDTH;
}
