export function drawHat(painter, { x, y, colors }) {
  const [straw, shade, edge] = colors.hat;
  const rows = [
    [7, 2, 0],
    [5, 6, 2],
    [3, 10, 3],
    [1, 14, 5],
  ];
  rows.forEach(([dx, width, shaded], row) => {
    painter.use(straw).rect(x + dx, y + row, width - shaded, 1);
    painter.use(shade).rect(x + dx + width - shaded, y + row, shaded, 1);
  });
  painter.use(edge).rect(x, y + rows.length, 16, 1);
}

export const BODY = [
  [6, 4],
  [6, 4],
  [6, 4],
  [4, 8],
  [2, 12],
  [1, 14],
  [1, 14],
];

export function drawShoulders(painter, { x, y, colors, rows = BODY }) {
  rows.forEach(([dx, width], row) => {
    painter.use(colors.hat[2]).rect(x + dx, y + 5 + row, width, 1);
    painter.use(colors.hat[1]).rect(x + dx, y + 5 + row, 1, 1);
  });
}
