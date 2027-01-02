const COLUMN = 8;

export function drawFloorShadow({ context }, { x, half, above, floorAt, ink }) {
  context.globalAlpha = Math.max(0.08, 0.36 - above * 0.003);
  context.fillStyle = ink;
  const from = Math.floor((x - half) / COLUMN) * COLUMN;
  for (let left = from; left < x + half; left += COLUMN) {
    context.fillRect(left, floorAt(left + COLUMN / 2), COLUMN, 2);
  }

  context.globalAlpha = 1;
}
