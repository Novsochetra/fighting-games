import { clamp } from './scalar.js';
import { add, cross, scale, subtract } from './vectors.js';

// Axes are three columns: right, up, forward. x is east, y is up, z is north.
export function axesFrom(heading, pitch, bank) {
  const forward = directionTo(heading, pitch);
  const levelRight = [Math.cos(heading), 0, -Math.sin(heading)];
  const levelUp = cross(forward, levelRight);
  const right = subtract(scale(levelRight, Math.cos(bank)), scale(levelUp, Math.sin(bank)));
  const up = add(scale(levelUp, Math.cos(bank)), scale(levelRight, Math.sin(bank)));

  return [right, up, forward];
}

export const directionTo = (azimuth, elevation) => [
  Math.sin(azimuth) * Math.cos(elevation),
  Math.sin(elevation),
  Math.cos(azimuth) * Math.cos(elevation),
];

export const axesAlong = (direction) =>
  axesFrom(Math.atan2(direction[0], direction[2]), Math.asin(clamp(direction[1], -1, 1)), 0);

export const place = (axes, local) =>
  add(add(scale(axes[0], local[0]), scale(axes[1], local[1])), scale(axes[2], local[2]));

function quaternionFrom([right, up, forward]) {
  const trace = right[0] + up[1] + forward[2];
  if (trace > 0) {
    const size = Math.sqrt(trace + 1) * 2;

    return [
      (up[2] - forward[1]) / size,
      (forward[0] - right[2]) / size,
      (right[1] - up[0]) / size,
      size / 4,
    ];
  }

  return quaternionFromLargest([right, up, forward]);
}

function quaternionFromLargest([right, up, forward]) {
  if (right[0] > up[1] && right[0] > forward[2]) {
    const size = Math.sqrt(1 + right[0] - up[1] - forward[2]) * 2;
    const sides = [size / 4, (up[0] + right[1]) / size, (forward[0] + right[2]) / size];

    return [...sides, (up[2] - forward[1]) / size];
  }

  if (up[1] > forward[2]) {
    const size = Math.sqrt(1 + up[1] - right[0] - forward[2]) * 2;
    const sides = [(up[0] + right[1]) / size, size / 4, (forward[1] + up[2]) / size];

    return [...sides, (forward[0] - right[2]) / size];
  }

  const size = Math.sqrt(1 + forward[2] - right[0] - up[1]) * 2;
  const sides = [(forward[0] + right[2]) / size, (forward[1] + up[2]) / size, size / 4];

  return [...sides, (right[1] - up[0]) / size];
}

function axesFromQuaternion([x, y, deep, real]) {
  return [
    [1 - 2 * (y * y + deep * deep), 2 * (x * y + deep * real), 2 * (x * deep - y * real)],
    [2 * (x * y - deep * real), 1 - 2 * (x * x + deep * deep), 2 * (y * deep + x * real)],
    [2 * (x * deep + y * real), 2 * (y * deep - x * real), 1 - 2 * (x * x + y * y)],
  ];
}

export function turnAxes(from, to, amount) {
  const start = quaternionFrom(from);
  const end = quaternionFrom(to);
  const alignment = start.reduce((total, value, i) => total + value * end[i], 0);

  const nearSide = alignment < 0 ? -1 : 1;
  const angle = Math.acos(clamp(alignment * nearSide, -1, 1));
  const isNear = angle < 0.001;
  const fromShare = isNear ? 1 - amount : Math.sin((1 - amount) * angle) / Math.sin(angle);
  const toShare = (isNear ? amount : Math.sin(amount * angle) / Math.sin(angle)) * nearSide;

  const blended = start.map((value, i) => value * fromShare + end[i] * toShare);
  const size = Math.hypot(...blended);

  return axesFromQuaternion(blended.map((value) => value / size));
}
