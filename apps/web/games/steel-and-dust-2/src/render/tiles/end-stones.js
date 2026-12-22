import { CELL } from './block-sheet.js';

const wrap = (value, size) => ((value % size) + size) % size;

// the widths of the whole stones a course ends in, from the stretch between its last joint and the
// wall's end: a sliver is shared out with the stone before it
function endWidths(stretch, stone) {
  if (stretch > CELL) {
    return [stretch];
  }

  const cells = (stretch + stone) / CELL;
  const first = Math.ceil(cells / 2) * CELL;

  return [first, cells * CELL - first];
}

// how far into a stone's picture the cell `offset` into a stone `width` wide reads: a narrower
// stone keeps both its rounded ends and gives up its middle
const intoStone = (offset, width, stone) =>
  offset === width - CELL && offset > 0 ? stone - CELL : offset;

function sourceIn(widths, { x, from, first, stone }) {
  let left = from;
  for (const width of widths) {
    if (x < left + width) {
      return x < left ? null : first + intoStone(x - left, width, stone);
    }

    left += width;
  }

  return null;
}

// a kit that names its stones (`wholeEnds`: how wide one is, how tall its course, and where each
// course's joints start) ends every course in a whole stone, never one the wall's end cuts through.
// Returns where in the world's tiling the cell at x, y is read from; `left` and `right` are the
// wall's ends there, or null where it runs on
export function endStoneX({ width: stone, course, shifts }, { x, y, left, right }) {
  const shift = shifts[wrap(Math.floor(y / course), shifts.length)];
  const first = x - wrap(x - shift, stone);

  if (right !== null) {
    const stretch = wrap(right - shift - 1, stone) + 1;
    const widths = endWidths(stretch, stone);
    const from = right - widths.reduce((sum, width) => sum + width);
    const source = sourceIn(widths, { x, from, first, stone });
    if (source !== null) {
      return source;
    }
  }

  if (left !== null) {
    const stretch = wrap(shift - left - 1, stone) + 1;
    const widths = endWidths(stretch, stone).reverse();

    return sourceIn(widths, { x, from: left, first, stone }) ?? x;
  }

  return x;
}

// how many cells past a wall's end its last two stones may reach
const reachOf = ({ width }) => width / CELL + 1;

export function endsNear(sidesOf, { column, row }, stones) {
  const reach = reachOf(stones);
  let left = null;
  let right = null;
  for (let step = 0; step < reach; step++) {
    if (left === null && sidesOf({ column: column - step, row }).left) {
      left = (column - step) * CELL;
    }

    if (right === null && sidesOf({ column: column + step, row }).right) {
      right = (column + step + 1) * CELL;
    }
  }

  return { left, right };
}
