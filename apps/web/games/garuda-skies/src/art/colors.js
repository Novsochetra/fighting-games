export const rgb = (code) => [1, 3, 5].map((start) => parseInt(code.slice(start, start + 2), 16));

export const unit = (code) => rgb(code).map((value) => value / 255);

export const mapColors = (table, change) =>
  Object.fromEntries(
    Object.entries(table).map(([name, value]) => [
      name,
      Array.isArray(value) ? value.map(change) : change(value),
    ]),
  );

export const paletteOf = (codes) => codes.trim().split(/\s+/).map(rgb);
