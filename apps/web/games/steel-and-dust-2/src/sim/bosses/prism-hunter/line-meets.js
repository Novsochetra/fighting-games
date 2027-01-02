// how much of the way between two values lies within a span: [the share it enters at, the share it leaves at]
function within([low, high], from, to) {
  const way = to - from;
  if (way === 0) {
    return from > low && from < high ? [0, 1] : [1, 0];
  }

  const shares = [(low - from) / way, (high - from) / way];

  return [Math.min(...shares), Math.max(...shares)];
}

export function lineMeets({ x, y, width, height }, { from, to }, half) {
  const across = within([x - half, x + width + half], from.x, to.x);
  const down = within([y - half, y + height + half], from.y, to.y);
  const enters = Math.max(0, across[0], down[0]);
  const leaves = Math.min(1, across[1], down[1]);

  return enters < leaves;
}
