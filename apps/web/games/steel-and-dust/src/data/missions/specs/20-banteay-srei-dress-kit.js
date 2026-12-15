export const each = (name, xs, where) =>
  xs.map((x) => (where === undefined ? [x, name] : [x, name, where]));

// each piece nudged a little off its step, so no rhythm shows
export function strew(names, [from, to], step = 22, where) {
  const out = [];
  for (let x = from, i = 0; x < to; x += step, i++) {
    const at = x + ((i * 7) % 9) - 4;
    out.push(
      where === undefined ? [at, names[i % names.length]] : [at, names[i % names.length], where],
    );
  }

  return out;
}

// `depth` counts rows down from the walk line to the piece's top
export const inWall = (items) => items.map(([x, name, depth]) => [x, name, -depth]);

export const overLip = (xs, names, lengths) =>
  xs.map((x, i) => [x, names[i % names.length], -lengths[i % lengths.length]]);
