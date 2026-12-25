import { lerp, smooth } from '../../sim/core.js';
import { cross, minus, size, unit } from '../vectors.js';
import { TUBE_FLOOR } from './cave-shape.js';

const ROOF = 4;
const STRIDE = 9;
const STEEPEST = 0.62;
const DOOR = 0.62;

const gap = (one, other) => Math.hypot(one.x - other.x, one.y - other.y, one.high - other.high);

// the shortest set of tunnels that joins every room, and one more so there is a way round
export function pairRooms(rooms) {
  const pairs = [];
  const joined = new Set([0]);

  while (joined.size < rooms.length) {
    let best = null;
    for (const from of joined) {
      rooms.forEach((room, to) => {
        const far = gap(rooms[from], room);
        if (!joined.has(to) && (!best || far < best.far)) {
          best = { from, to, far };
        }
      });
    }

    joined.add(best.to);
    pairs.push(best);
  }

  const isPaired = (from, to) =>
    pairs.some(
      (pair) => (pair.from === from && pair.to === to) || (pair.from === to && pair.to === from),
    );
  const spare = rooms
    .flatMap((room, from) => rooms.map((other, to) => ({ from, to, far: gap(room, other) })))
    .filter(({ from, to }) => from < to && !isPaired(from, to))
    .sort((one, other) => one.far - other.far);

  return [...pairs, ...spare.slice(0, 1)];
}

export function doorOf(room, toward, wide) {
  const way = Math.atan2(toward.y - room.y, toward.x - room.x);

  return {
    x: room.x + Math.cos(way) * room.wide * DOOR,
    y: room.y + Math.sin(way) * room.wide * DOOR,
    high: room.high - room.floor + wide * TUBE_FLOOR,
    wide,
  };
}

function eased(points) {
  for (let i = 1; i < points.length; i++) {
    const [one, other] = [points[i - 1], points[i]];
    const most = Math.hypot(one.x - other.x, one.y - other.y) * STEEPEST;
    other.high = Math.min(other.high, one.high + most);
  }

  for (let i = points.length - 1; i > 0; i--) {
    const [one, other] = [points[i - 1], points[i]];
    const most = Math.hypot(one.x - other.x, one.y - other.y) * STEEPEST;
    one.high = Math.min(one.high, other.high + most);
  }

  return points;
}

export function windingPath(site, from, to, { random, openEnd = 0 }) {
  const far = Math.hypot(to.x - from.x, to.y - from.y);
  const count = Math.max(2, Math.ceil(far / STRIDE));
  const bends = [random.range(-0.24, 0.24) * far, random.range(-0.14, 0.14) * far];
  const across = { x: -(to.y - from.y) / (far || 1), y: (to.x - from.x) / (far || 1) };
  const points = [];

  for (let i = 0; i <= count; i++) {
    const share = i / count;
    const isEnd = i === 0 || i === count;
    const bow =
      Math.sin(share * Math.PI) * bends[0] * (1 - openEnd * share) +
      Math.sin(share * Math.PI * 2) * bends[1] * (1 - openEnd * share);
    const x = lerp(from.x, to.x, share) + across.x * bow;
    const y = lerp(from.y, to.y, share) + across.y * bow;

    const wide = lerp(from.wide, to.wide, share) * (isEnd ? 1 : random.range(0.86, 1.2));

    const wanted = lerp(from.high, to.high, smooth(0, 1, share));
    const roof = site.groundAt(x, y) - wide - ROOF;
    const isRoofed = !isEnd && far * (1 - share) > openEnd * 16;

    points.push({ x, y, wide, high: isRoofed ? Math.min(wanted, roof) : wanted });
  }

  return openEnd ? points : eased(points);
}

export function tubeBetween(site, one, other, floor = TUBE_FLOOR) {
  const from = site.place(one.x, one.y, one.high);
  const to = site.place(other.x, other.y, other.high);
  const way = minus(to, from);

  return {
    from,
    way,
    longSquared: size(way) ** 2,
    wide: one.wide,
    wideEnd: other.wide,
    floor,
    up: uprightTo(from, way),
  };
}

// a floor is flat across the tunnel but climbs along with it
function uprightTo(from, way) {
  const up = unit(from);
  const side = cross(way, up);

  return size(side) < 0.2 * size(way) ? up : unit(cross(side, way));
}

export const tubesAlong = (site, points) =>
  points.slice(1).map((point, i) => tubeBetween(site, points[i], point));
