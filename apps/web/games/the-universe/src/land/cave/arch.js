import { minus, unit } from '../vectors.js';
import { TUBE_FLOOR } from './cave-shape.js';
import { tubesAlong } from './tunnels.js';

const ARCH = { widest: 11, least: 7, roof: 5, reach: 46 };

function edgeOf(site, spot, { side, level }) {
  for (let far = 10; far < ARCH.reach; far += 2) {
    const [x, y] = [spot.x + spot.across.x * side * far, spot.y + spot.across.y * side * far];
    if (site.groundAt(x, y) < level) {
      return { x, y, far };
    }
  }

  return null;
}

export function digArch(site, road, { random, rooms, seaAboveTop }) {
  for (const metres of [70, 95, 120, 50]) {
    const spot = road.spotAt(metres);
    const wide = random.range(ARCH.least, ARCH.widest);
    const isClear =
      spot && rooms.every((room) => Math.hypot(room.x - spot.x, room.y - spot.y) > room.wide + 26);
    const high = isClear ? site.groundAt(spot.x, spot.y) - ARCH.roof - wide * 1.25 : 0;
    const level = high - wide * TUBE_FLOOR + 1.5;
    const edges = isClear ? [1, -1].map((side) => edgeOf(site, spot, { side, level })) : [];

    if (edges.length && edges.every(Boolean) && level > seaAboveTop) {
      return archThrough(site, { spot, wide, high }, edges);
    }
  }

  return null;
}

function archThrough(site, { spot, wide, high }, edges) {
  const [from, to] = edges.map(({ far }, i) => {
    const reach = (far + 12) * (i ? -1 : 1);

    return {
      x: spot.x + spot.across.x * reach,
      y: spot.y + spot.across.y * reach,
      wide: wide * 1.15,
      high,
    };
  });
  const middle = { x: spot.x, y: spot.y, wide, high };
  const centre = site.place(spot.x, spot.y, high);

  return {
    tubes: tubesAlong(site, [from, middle, to]),
    openings: edges.map(({ x, y }) => {
      const at = site.place(x, y, high);

      return { kind: 'arch', at, out: unit(minus(at, centre)), wide: wide * 1.05 };
    }),
  };
}
