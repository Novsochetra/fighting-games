export function snap(value, grid) {
  return grid > 1 ? Math.round(value / grid) * grid : Math.round(value);
}
