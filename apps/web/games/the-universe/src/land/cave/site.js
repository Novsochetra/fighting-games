import { along, dot, flatFrame, minus, scale, size, unit } from '../vectors.js';

// a flat map laid on the hub: metres east and north of it, and metres above its top
export function makeSite({ at, top, land, radius }) {
  const { up, east, north } = flatFrame(at);
  const aim = (x, y) => unit(along(along(up, east, x / radius), north, y / radius));

  return {
    up,
    top,
    middle: scale(up, top),
    aim,
    place: (x, y, high) => scale(aim(x, y), top + high),
    groundAt: (x, y) => land(aim(x, y)) - top,

    readPlace(spot) {
      const away = unit(spot);
      const flat = scale(minus(away, scale(up, dot(away, up))), radius / dot(away, up));

      return { x: dot(flat, east), y: dot(flat, north), high: size(spot) - top };
    },
  };
}

const RINGS = [0, 0.45, 0.85];
const ROUND = 8;

export function coverOver(site, { x, y, wide, tall }) {
  let least = Infinity;

  for (const ring of RINGS) {
    const ceiling = tall * Math.sqrt(1 - ring * ring);
    for (let i = 0; i < (ring ? ROUND : 1); i++) {
      const turn = (i / ROUND) * Math.PI * 2;
      const ground = site.groundAt(
        x + Math.cos(turn) * ring * wide,
        y + Math.sin(turn) * ring * wide,
      );
      least = Math.min(least, ground - ceiling);
    }
  }

  return least;
}
