import { add, cross, curveAt, dot, flipped, minus, unit } from './vectors.js';

const NUDGE = 1e-3;

const pinch = (value, square) => Math.sign(value) * Math.abs(value) ** (2 / square);

function ringPlaceAt(rings, height) {
  const rising = rings.at(-1).y > rings[0].y ? 1 : -1;
  const next = rings.findIndex((ring) => (ring.y - height) * rising >= 0);

  if (next <= 0) {
    return next === 0 ? 0 : rings.length - 1;
  }

  const [from, to] = [rings[next - 1].y, rings[next].y];

  return next - 1 + (height - from) / (to - from);
}

function rowOf({ x = 0, depth = 0, wide, front = wide, back = front, square = 2 }) {
  return [x, depth, wide, front, back, square];
}

function reader(rings) {
  const rows = rings.map(rowOf);
  const read = new Map();

  return (height) => {
    if (!read.has(height)) {
      read.set(height, curveAt(rows, ringPlaceAt(rings, height)));
    }

    return read.get(height);
  };
}

const coreOf = (rowAt) => (_, height) => {
  const [x, depth] = rowAt(height);

  return [x, height, depth];
};

// A skin gives the point at a turn round the body (0 front, 0.25 its left, 0.5 back) and a height.
export function limbSkin(rings) {
  const rowAt = reader(rings);

  return {
    at(turn, height) {
      const [x, depth, wide, front, back, square] = rowAt(height);
      const angle = turn * Math.PI * 2;
      const ahead = Math.cos(angle);

      return [
        x + wide * pinch(Math.sin(angle), square),
        height,
        depth + (ahead > 0 ? front : back) * pinch(ahead, square),
      ];
    },

    core: coreOf(rowAt),
  };
}

export function faceSkin(rings, way = 1) {
  const rowAt = reader(rings);

  return {
    at(across, height) {
      const [x, depth, wide, front, back, square] = rowAt(height);
      const share = Math.min(1, Math.abs((across - x) / wide));
      const bulge = (1 - share ** square) ** (1 / square);

      return [across, height, depth + way * (way > 0 ? front : back) * bulge];
    },

    core: coreOf(rowAt),
  };
}

export const laid = (skin, place) => ({
  at: (across, along) => place(skin.at(across, along)),
  core: (across, along) => place(skin.core(across, along)),
});

export function spotOn(skin, across, along) {
  const at = skin.at(across, along);
  const sideways = minus(skin.at(across + NUDGE, along), skin.at(across - NUDGE, along));
  const upward = minus(skin.at(across, along + NUDGE), skin.at(across, along - NUDGE));
  const out = unit(cross(sideways, upward));

  return { at, out: dot(out, minus(at, skin.core(across, along))) < 0 ? flipped(out) : out };
}

export const raised = ({ at, out }, rise) => ({ at: add(at, out, rise), out });
