import { GROUND_Y } from '../../../config.js';
import { lastOf } from '../../../lib/lists.js';

const TILE = 16;

export const riseOf = (row) => GROUND_Y - row;

// every zone is laid in the columns and the screen rows of its design; `left` is where the design's
// first column lies from the zone's left wall, which keeps its blocks on the world's own columns
export const designOf = (left) => {
  const at = (x) => left + x;

  // a ground written as floors, [column, row], each level up to the next one's sheer step; `from`
  // and `to` are offsets from the zone's left wall, and `row` is what the road before comes in at
  const floors = ({ from, to, row }, steps) => {
    const rows = [row, ...steps.map((step) => step[1])];
    const corners = steps.flatMap(([x, next], i) => [
      [at(x), riseOf(rows[i])],
      [at(x), riseOf(next)],
    ]);

    return [[from, riseOf(row)], ...corners, [to, riseOf(lastOf(rows))]];
  };

  // stretches whose floor is a picture of its own, [from, to, the row its tiles end on]: where that
  // is the floor's own row, no tile is laid at all
  const hollows = (rows) => rows.map(([from, to, row]) => [at(from), at(to), riseOf(row)]);

  // the same floors where every one of them is a picture and no tile is laid; `from` lies on the blocks'
  // grid, and a block goes with the floor under its middle
  const painted = ({ from, to, row }, steps) => {
    const block = (x) => from + Math.ceil((at(x) - from - TILE / 2) / TILE) * TILE;
    const starts = [[from, row], ...steps.map(([x, next]) => [block(x), next])];

    return starts.map(([start, floor], i) => [start, starts[i + 1]?.[0] ?? to, riseOf(floor)]);
  };

  const gaps = (spans) => spans.map(([from, to]) => [at(from), at(to), 'pool', 'grey']);

  // what is stood on is painted in the scene, so none of the decks has a picture: [column, width, row]
  const deck = ([x, width, row], rest) => ({
    at: at(x),
    width,
    top: riseOf(row),
    kind: 'tile',
    bare: true,
    ...rest,
  });

  const highWays = (rows) => rows.map((row) => deck(row, { roof: true }));
  // the painted boards themselves, a little over the blocks' own row
  const boards = (rows) => rows.map((row) => deck(row, { tread: true }));

  // high ways that feet step along from one to the next, as up a sloping roof
  const highSteps = (rows) => rows.map((row) => deck(row, { roof: true, tread: true }));

  const standing = (kind, x, row) => [kind, at(x), riseOf(row)];

  return { at, floors, hollows, painted, gaps, highWays, highSteps, boards, standing };
};
