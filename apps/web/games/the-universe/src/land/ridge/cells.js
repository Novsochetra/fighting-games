import { clamp } from '../../sim/core.js';
import { apart, between, minus, dot, unit } from '../vectors.js';
import { CELLS, INFLUENCE, MOST_LINKS, WARP } from './shape.js';

const FACES = 6;
const FACE_AXES = [
  [0, 1, 2],
  [1, 2, 0],
  [2, 0, 1],
];

function axisOf(at) {
  const [x, y, deep] = at.map(Math.abs);
  if (x >= y && x >= deep) {
    return 0;
  }

  return y >= deep ? 1 : 2;
}

export function cellOf(at) {
  const axis = axisOf(at);
  const [main, across, along] = FACE_AXES[axis];
  const big = Math.abs(at[main]);
  const column = clamp(Math.floor((at[across] / big + 1) * 0.5 * CELLS), 0, CELLS - 1);
  const row = clamp(Math.floor((at[along] / big + 1) * 0.5 * CELLS), 0, CELLS - 1);
  const face = axis * 2 + (at[main] < 0 ? 1 : 0);

  return (face * CELLS + row) * CELLS + column;
}

function cornerOf(face, column, row) {
  const [main, across, along] = FACE_AXES[face >> 1];
  const at = [0, 0, 0];
  at[main] = face & 1 ? -1 : 1;
  at[across] = (column / CELLS) * 2 - 1;
  at[along] = (row / CELLS) * 2 - 1;

  return unit(at);
}

export function placeOnLink(at, from, to) {
  const way = minus(to, from);
  const share = clamp(dot(minus(at, from), way) / dot(way, way));

  return { share, far: apart(at, unit(between(from, to, share))) };
}

function linksNear({ hubs, links, radius }, middle, reach) {
  const near = [];

  links.forEach(({ from, to, length }, id) => {
    if (apart(middle, hubs[from].at) > length + reach / radius) {
      return;
    }

    const far = placeOnLink(middle, hubs[from].at, hubs[to].at).far * radius;
    if (far < reach) {
      near.push({ id, far });
    }
  });

  return near.sort((one, other) => one.far - other.far);
}

// a cell lists every link whose flank may reach it, and says apart from that whether a link is so
// near that a point moved by the warp could land under one
export function makeCells(network) {
  const count = FACES * CELLS * CELLS;
  const lists = new Float32Array(count * MOST_LINKS).fill(-1);
  const isNear = new Uint8Array(count);
  let fullest = 0;

  for (let cell = 0; cell < count; cell++) {
    const face = Math.floor(cell / (CELLS * CELLS));
    const row = Math.floor(cell / CELLS) % CELLS;
    const column = cell % CELLS;
    const middle = cornerOf(face, column + 0.5, row + 0.5);

    const corner = Math.max(
      ...[0, 1, 2, 3].map((id) =>
        apart(middle, cornerOf(face, column + (id & 1), row + (id >> 1))),
      ),
    );
    const reach = INFLUENCE + corner * network.radius;

    const near = linksNear(network, middle, reach + WARP.reach * 1.8);
    const under = near.filter(({ far }) => far < reach);

    isNear[cell] = near.length ? 1 : 0;
    fullest = Math.max(fullest, under.length);
    under.slice(0, MOST_LINKS).forEach(({ id }, i) => {
      lists[cell * MOST_LINKS + i] = id;
    });
  }

  return { lists, isNear, fullest };
}
