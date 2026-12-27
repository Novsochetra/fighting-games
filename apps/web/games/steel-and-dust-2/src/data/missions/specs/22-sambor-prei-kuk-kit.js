const COLUMN = 16;

// tiles are laid on the world's 16 px columns, which a zone's left wall does not stand on, so each
// zone counts its columns from the first one past its wall
export const colsFrom = (offset) => (column) => column * COLUMN + offset;

// the ground as runs, each [column, rise] holding from that column on to the next; before the
// first the road stands at `before`, and the last holds to `end`
export function groundOf(col, runs, { before = runs[0][1], end }) {
  const points = [
    [-300, before],
    [col(runs[0][0]), before],
  ];
  runs.forEach(([column, rise], i) => {
    const next = runs[i + 1] ? col(runs[i + 1][0]) : end;
    points.push([col(column), rise], [next, rise]);
  });

  return points;
}

// masses as [first column, past the last, top, bottom], for `blocks`, `backs` and `hollows`
export const masses = (col, spans) =>
  spans.map(([from, to, top, bottom, ...rest]) => [col(from), col(to), top, bottom, ...rest]);

// a road over another: a deck of the kit that raiders under it leap up onto
export const roof = (col, [from, to], top, extra = {}) => ({
  at: col(from),
  width: (to - from) * COLUMN,
  top,
  kind: 'tile',
  depth: 16,
  roof: true,
  ...extra,
});

export const ledge = (col, [from, to], top, extra = {}) => ({
  at: col(from),
  width: (to - from) * COLUMN,
  top,
  kind: 'tile',
  depth: 8,
  ...extra,
});

// a deck with a picture of its own (its mission's decks or pieces file), as wide as its columns
export const deck = (col, [from, to], top, { kind, ...extra }) => ({
  at: col(from),
  width: (to - from) * COLUMN,
  top,
  kind,
  ...extra,
});
