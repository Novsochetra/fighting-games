export const dot = (one, other) => one[0] * other[0] + one[1] * other[1] + one[2] * other[2];
export const add = (one, other) => [one[0] + other[0], one[1] + other[1], one[2] + other[2]];
export const minus = (one, other) => [one[0] - other[0], one[1] - other[1], one[2] - other[2]];
export const scale = (one, by) => [one[0] * by, one[1] * by, one[2] * by];
export const along = (from, way, far) => [
  from[0] + way[0] * far,
  from[1] + way[1] * far,
  from[2] + way[2] * far,
];
export const size = (one) => Math.hypot(one[0], one[1], one[2]);
export const apart = (one, other) =>
  Math.hypot(one[0] - other[0], one[1] - other[1], one[2] - other[2]);
export const unit = (one) => scale(one, 1 / (size(one) || 1));
export const between = (one, other, share) => along(one, minus(other, one), share);
export const cross = (one, other) => [
  one[1] * other[2] - one[2] * other[1],
  one[2] * other[0] - one[0] * other[2],
  one[0] * other[1] - one[1] * other[0],
];

export function flatFrame(up) {
  const helper = Math.abs(up[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
  const east = unit(cross(helper, up));

  return { up, east, north: cross(up, east) };
}
