export const add = (from, by, times = 1) => [
  from[0] + by[0] * times,
  from[1] + by[1] * times,
  from[2] + by[2] * times,
];

export const minus = (to, from) => [to[0] - from[0], to[1] - from[1], to[2] - from[2]];
export const flipped = (vector) => [-vector[0], -vector[1], -vector[2]];
export const dot = (one, other) => one[0] * other[0] + one[1] * other[1] + one[2] * other[2];
export const mix = (one, other, share) => one.map((value, i) => value + (other[i] - value) * share);

export const cross = (one, other) => [
  one[1] * other[2] - one[2] * other[1],
  one[2] * other[0] - one[0] * other[2],
  one[0] * other[1] - one[1] * other[0],
];

export function unit(vector) {
  const [x, y, depth] = vector;
  const length = Math.sqrt(x * x + y * y + depth * depth);

  return length > 1e-9 ? [x / length, y / length, depth / length] : [0, 1, 0];
}

export const between = (from, to, steps) =>
  Array.from({ length: steps + 1 }, (_, i) => from + ((to - from) * i) / steps);

// Catmull-Rom: a smooth curve through every point
export function curveAt(points, at) {
  const last = points.length - 1;
  const i = Math.min(Math.floor(at), last - 1);
  const share = at - i;
  const [before, from, to, after] = [i - 1, i, i + 1, i + 2].map(
    (place) => points[Math.max(0, Math.min(last, place))],
  );

  return from.map((value, j) => {
    const slope = (to[j] - before[j]) / 2;
    const next = (after[j] - value) / 2;
    const gap = value - to[j];

    return (
      value +
      share * (slope + share * (-3 * gap - 2 * slope - next + share * (2 * gap + slope + next)))
    );
  });
}

export const curve = (points, steps) =>
  between(0, points.length - 1, steps).map((at) => curveAt(points, at));

export function loop(points, steps) {
  const around = [points.at(-1), ...points, points[0], points[1]];

  return Array.from({ length: steps }, (_, i) => curveAt(around, 1 + (i / steps) * points.length));
}
