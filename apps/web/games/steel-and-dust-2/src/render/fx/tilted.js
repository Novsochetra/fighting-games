const spans = (long, parts) =>
  Array.from({ length: parts }, (_, i) => {
    const from = Math.round((i * long) / parts);

    return { from, long: Math.round(((i + 1) * long) / parts) - from };
  });

// a small picture leaning over, its foremost end `fall` pixels lower than its other: every step of it a
// whole pixel, its upright sides leaning by as much as its level ones. Each part is drawn a pixel over
// the next, so that none of the steps leaves a gap
export function drawTilted(context, { image, x, y, direction, fall }) {
  const { width, height } = image;
  const lean = Math.round((fall * height) / width);
  const left = Math.round(x - width / 2);
  const rows = spans(height, lean + 1);
  const columns = spans(width, fall + 1);
  rows.forEach((row, down) => {
    columns.forEach((column, along) => {
      const step = direction > 0 ? along : fall - along;
      const wide = Math.min(column.long + 1, width - column.from);
      const tall = Math.min(row.long + 1, height - row.from);
      const aside = direction * (Math.round(lean / 2) - down);
      const at = [left + column.from + aside, y + row.from + step - Math.floor(fall / 2)];
      context.drawImage(image, column.from, row.from, wide, tall, ...at, wide, tall);
    });
  });
}
