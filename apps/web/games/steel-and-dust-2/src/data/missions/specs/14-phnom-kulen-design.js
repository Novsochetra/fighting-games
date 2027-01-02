import { GROUND_Y } from '../../../config.js';

// the share of his pace a hero keeps in water to his knees
const WADE = 0.84;

const riseOf = (row) => GROUND_Y - row;

// for `painted`, a zone whose rock is whole paintings of the scene, where no tile is laid from over the screen
// to under it
const [OVER, UNDER] = [-32, 648];
export const allPainted = (wide) => [0, wide, OVER, UNDER];

// every zone is written in the columns and the screen rows of its design
// (concepts/stages/phnom-kulen-2/scene/); `left` is where the design's first column lies from the
// zone's left wall, which keeps its blocks on the world's own columns
export function designOf(left) {
  const at = (x) => left + x;
  const span = ([from, to, ...rows]) => [at(from), at(to), ...rows.map(riseOf)];

  // the floors, [column, row], each level up to the next one's sheer step, from the first column of
  // the road to the column `to`
  const floors = ({ from = 0, to, row }, steps) => {
    const rows = [row, ...steps.map(([, next]) => next)];
    const corners = steps.flatMap(([x, next], i) => [
      [at(x), riseOf(rows[i])],
      [at(x), riseOf(next)],
    ]);

    return [[at(from), riseOf(row)], ...corners, [at(to), riseOf(rows[rows.length - 1])]];
  };

  // what is stood on is painted in the scene or is the top of a block, so no deck has a picture of
  // its own: [column, width, row]
  const deck = ([x, width, row], rest) => ({
    at: at(x),
    width,
    top: riseOf(row),
    kind: 'tile',
    bare: true,
    ...rest,
  });

  return {
    at,
    floors,
    // where a painted roof stops a head: [from, to, top row, foot row]
    ceilings: (rows) => rows.map((row) => [...span(row), { solid: true, bare: true }]),
    // where the floor is a painting: [from, to, its row, the row the tiles under it begin on]
    painted: (rows) => rows.map(span),
    // a high way raiders leap up to from under it, and one feet step along, as over a rock's back
    highWays: (rows) => rows.map((row) => deck(row, { roof: true })),
    highSteps: (rows) => rows.map((row) => deck(row, { roof: true, tread: true })),
    // a painted floor a little over the blocks' own rows
    boards: (rows) => rows.map((row) => deck(row, { tread: true })),

    // clear water a hero wades: [from, to, the row of its line]
    waters: (rows) =>
      rows.map(([from, to, row]) => [at(from), at(to), { wade: WADE, rise: riseOf(row) }]),

    standing: (kind, x, row) => [kind, at(x), riseOf(row)],
  };
}

// small things by the left end of their picture and the row under their foot, as the design has
// them, set on the ground there: [name, column, foot]
export function dressOf({ at, art }, steps, pieces) {
  // a picture may begin a little before the zone's own first column
  const groundAt = (x) => steps.filter(([from], i) => i === 0 || from <= x).pop()[1];

  return pieces.map(([name, x, foot]) => [at(x), `pk2-${art}-${name}`, groundAt(x) - foot]);
}
