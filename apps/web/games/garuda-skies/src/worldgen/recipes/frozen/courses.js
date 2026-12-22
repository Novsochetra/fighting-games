import { TILE } from '../../../config.js';
import { clamp, mix } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';
import { FJORDS, GLACIERS, LAKES } from './plan.js';

const SIZE = 512;
const MASK = SIZE - 1;
const CELL = TILE / SIZE;

const between = (from, to, share) => from.map((value, i) => mix(value, to[i], share));

function rounded(points) {
  const inner = points
    .slice(1)
    .flatMap((point, i) => [between(points[i], point, 0.25), between(points[i], point, 0.75)]);

  return [points[0], ...inner, points[points.length - 1]];
}

function segmentsOf(course) {
  const points = rounded(rounded(course)).map(([x, y, half]) => [x * TILE, y * TILE, half]);
  let along = 0;

  return points.slice(1).map((to, i) => {
    const from = points[i];
    const aheadX = to[0] - from[0];
    const aheadY = to[1] - from[1];
    const long = Math.sqrt(aheadX * aheadX + aheadY * aheadY);
    along += long;

    return { from, to, aheadX, aheadY, long, along: along - long };
  });
}

function stampCell({ gap, along, side }, segment, column, row) {
  const { from, to, aheadX, aheadY, long } = segment;
  const awayX = column * CELL - from[0];
  const awayY = row * CELL - from[1];
  const share = clamp((awayX * aheadX + awayY * aheadY) / (long * long), 0, 1);
  const missX = awayX - aheadX * share;
  const missY = awayY - aheadY * share;
  const distance = Math.sqrt(missX * missX + missY * missY);
  const half = mix(from[2], to[2], share);
  const index = (row & MASK) * SIZE + (column & MASK);

  if (distance - half < gap[index]) {
    gap[index] = distance - half;
    along[index] = segment.along + share * long;
    side[index] = (awayX * aheadY - awayY * aheadX > 0 ? distance : -distance) / half;
  }
}

function stampSegment(sheets, segment, reach) {
  const { from, to } = segment;
  const wide = reach + Math.max(from[2], to[2]);
  const lastColumn = (Math.max(from[0], to[0]) + wide) / CELL;
  const lastRow = (Math.max(from[1], to[1]) + wide) / CELL;

  for (let row = Math.floor((Math.min(from[1], to[1]) - wide) / CELL); row <= lastRow; row++) {
    const first = Math.floor((Math.min(from[0], to[0]) - wide) / CELL);
    for (let column = first; column <= lastColumn; column++) {
      stampCell(sheets, segment, column, row);
    }
  }
}

function readSheet(sheet, mapX, mapY) {
  const x = mapX * SIZE;
  const y = mapY * SIZE;
  const column = Math.floor(x);
  const row = Math.floor(y);
  const low = (row & MASK) * SIZE;
  const high = ((row + 1) & MASK) * SIZE;
  const left = column & MASK;
  const right = (column + 1) & MASK;
  const near = mix(sheet[low + left], sheet[low + right], x - column);

  return mix(near, mix(sheet[high + left], sheet[high + right], x - column), y - row);
}

function bent(sheet) {
  const result = new Float32Array(SIZE * SIZE);
  const bend = { period: 9, octaves: 3 };

  for (let index = 0; index < result.length; index++) {
    const x = (index & MASK) / SIZE;
    const y = Math.floor(index / SIZE) / SIZE;
    const bendX = fractal(x, y, { ...bend, salt: 311 }) * 0.045;
    const bendY = fractal(x, y, { ...bend, salt: 347 }) * 0.045;
    result[index] = readSheet(sheet, x + bendX, y + bendY);
  }

  return result;
}

function drawCourses(courses, reach) {
  const blank = () => new Float32Array(SIZE * SIZE);
  const sheets = { gap: blank().fill(reach), along: blank(), side: blank().fill(9) };
  courses.flatMap(segmentsOf).forEach((segment) => stampSegment(sheets, segment, reach));

  return { gap: bent(sheets.gap), along: bent(sheets.along), side: bent(sheets.side) };
}

function courseReader(courses, reach) {
  let sheets = null;

  return (name, mapX, mapY) => {
    sheets ??= drawCourses(courses, reach);

    return readSheet(sheets[name], mapX, mapY);
  };
}

// 'gap': metres beyond the course's edge, below zero inside it. 'along': metres from its first
// point. 'side': how far across it, -1 to 1 between its banks.
export const fjord = courseReader(FJORDS, 1500);
export const glacier = courseReader(GLACIERS, 700);
export const lake = courseReader(LAKES, 700);
