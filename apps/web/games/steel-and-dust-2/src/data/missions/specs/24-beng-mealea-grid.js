import { lastOf } from '../../../lib/lists.js';

const COLUMN = 16;
const ROAD = 300;

// tiles are laid on the world's 16 px columns, which a zone's left wall seldom stands on: each zone
// counts its columns from the first one past its wall, `pad` px in
export const colsFrom = (pad) => (column) => column * COLUMN + pad;

// the ground as floors, each [column, rise] level from there on to the next one's sheer step, over the
// road before the zone from `before` and to the zone's `end`
export function groundOf(col, floors, { before = floors[0][1], end }) {
  const corners = floors.flatMap(([column, rise], i) => [
    [col(column), i ? floors[i - 1][1] : before],
    [col(column), rise],
  ]);

  return [[-ROAD, before], ...corners, [end, lastOf(floors)[1]]];
}

// a floor a painting shows lies in a hollow of its own rise, as an underside on the walk line takes the kit's
// picture away whole: [column, past it, its rise] for each floor, the last one up to `paintedTo`
export const paintedHollows = (floors, paintedTo) =>
  floors.map(([column, rise], i) => [column, floors[i + 1]?.[0] ?? paintedTo, rise]);

// [first column, past the last, ...rows] as offsets, for `hollows`, `blocks`, `backs`, `moats`,
// `shallows` and `materials`
export const spans = (col, list) =>
  list.map(([from, to, ...rest]) => [col(from), col(to), ...rest]);

// a ceiling's blocks, [first column, past the last, underside]: they go up past the screen's top, stop a
// rising head and are painted with the rest of the zone (`pass-road`)
const OVER_SCREEN = 216;

export const vault = (col, list) =>
  list.map(([from, to, underside]) => [
    col(from),
    col(to),
    OVER_SCREEN,
    underside,
    { solid: true, bare: true },
  ]);

const deckOf = (col, [from, to], top, extra) => ({
  at: col(from),
  width: (to - from) * COLUMN,
  top,
  ...extra,
});

// a road over another, of the zone's own stone: raiders under it leap up onto it
export const roof = (col, span, top, extra = {}) =>
  deckOf(col, span, top, { kind: 'tile', depth: 8, roof: true, ...extra });

export const ledge = (col, span, top, extra = {}) =>
  deckOf(col, span, top, { kind: 'tile', depth: 8, ...extra });

// a deck with a picture of its own, `kind`, one of the `decks` of the zone's pieces
// (src/data/backdrops/beng-mealea-<zone>-pieces.js), as wide as its columns
export const deck = deckOf;
