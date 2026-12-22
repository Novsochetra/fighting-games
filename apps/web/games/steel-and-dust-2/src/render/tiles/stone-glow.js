import { channels } from '../../lib/color.js';

// a lamp's light on the stone behind it falls off in rings: how far out of its reach each goes, and
// how strong it is
const RINGS = [
  [0.36, 1],
  [0.6, 0.66],
  [0.81, 0.38],
  [1, 0.18],
];
const FLATNESS = 0.86;

// and it lies in a long low pool on the floor under it, the face below that hardly lit
const POOL = { reach: 1.2, rows: 7, rings: [0.55, 1], strengths: [0.95, 0.5] };
const BELOW = 0.4;

// how far the stone turns to the lamp's colour, and how much more a stone's edge facing it does
const MOST = 0.82;
const EDGE = { from: 12, light: 0.34 };

const lightness = (data, at) => data[at] * 0.3 + data[at + 1] * 0.59 + data[at + 2] * 0.11;

// a ring is as uneven as the wall it falls on, by at most this share of its reach
const UNEVEN = 0.121;

function ringEdge(angle, seed) {
  return 1 + 0.07 * Math.sin(angle * 3 + seed) + 0.05 * Math.sin(angle * 7 + seed * 2.3);
}

function ringAt(far) {
  for (let i = 0; i < RINGS.length; i++) {
    if (far <= RINGS[i][0]) {
      return RINGS[i][1];
    }
  }

  return 0;
}

// a lamp lights thousands of pixels, and few lie near enough to a ring's edge for its unevenness,
// slow to work out, to matter
function wallLight({ x, y, reach }, across, down) {
  const [sideways, upright] = [across - x, (down - y) / FLATNESS];
  const near = Math.sqrt(sideways * sideways + upright * upright) / reach;
  const ring = ringAt(near / (1 + UNEVEN));
  if (ring === ringAt(near / (1 - UNEVEN))) {
    return ring;
  }

  const angle = Math.atan2(down - y, sideways);

  return ringAt(Math.hypot(sideways, upright) / reach / ringEdge(angle, x));
}

function floorLight({ x, floor, reach }, across, down) {
  if (Math.abs(down - floor - 1) > POOL.rows) {
    return 0;
  }

  const far = Math.hypot((across - x) / (reach * POOL.reach), (down - floor - 1) / POOL.rows);
  const ring = POOL.rings.findIndex((edge) => far <= edge);

  return ring < 0 ? 0 : POOL.strengths[ring];
}

export function lampLightAt(lamp, across, down) {
  const wall = wallLight(lamp, across, down);
  if (lamp.floor === null) {
    return wall;
  }

  const onWall = down > lamp.floor + 2 ? wall * BELOW : wall;

  return Math.max(onWall, floorLight(lamp, across, down));
}

export const lampBox = ({ x, y, reach, floor }) => {
  const wide = reach * Math.max(1.12, floor === null ? 0 : POOL.reach);

  return {
    from: x - wide,
    to: x + wide,
    top: y - reach,
    bottom: Math.max(y + reach, (floor ?? 0) + 1 + POOL.rows),
  };
};

// a stone's edge faces the lamp where the next pixel toward it is a good deal darker: a joint
function isFacing({ data, width, height }, { lamp, column, row, left, top }) {
  const [across, down] = [lamp.x - left - column, lamp.y - top - row];
  const sideways = Math.abs(across) > Math.abs(down);
  const nextColumn = column + (sideways ? Math.sign(across) : 0);
  const nextRow = row + (sideways ? 0 : Math.sign(down));
  if (nextColumn < 0 || nextColumn >= width || nextRow < 0 || nextRow >= height) {
    return false;
  }

  const next = (nextRow * width + nextColumn) * 4;

  return lightness(data, (row * width + column) * 4) - lightness(data, next) > EDGE.from;
}

function lightPixel({ data }, { at, light, edge, warm }, lit) {
  const tone = lightness(data, at) * (1 + 0.95 * light) + 255 * (0.08 * light + edge);
  const turn = MOST * (0.35 + 0.65 * light);
  for (let i = 0; i < 3; i++) {
    lit[at + i] = data[at + i] * (1 - turn) + tone * warm[i] * turn;
  }

  lit[at + 3] = data[at + 3];
}

// the stone in `pixels` as the lamp lights it, clear wherever its light does not reach or no stone
// is: laid over the stone itself, more or less of it as the flame flickers
export function litPixels(pixels, { lamp, color, left, top }) {
  const { data, width, height } = pixels;
  const lit = new Uint8ClampedArray(data.length);
  const warm = channels(color).map((channel) => channel / 255);
  for (let i = 0; i < width * height; i++) {
    const [column, row] = [i % width, Math.floor(i / width)];
    const light = data[i * 4 + 3] && lampLightAt(lamp, left + column, top + row);
    if (light) {
      const edge = isFacing(pixels, { lamp, column, row, left, top }) ? EDGE.light * light : 0;
      lightPixel(pixels, { at: i * 4, light, edge, warm }, lit);
    }
  }

  return lit;
}
