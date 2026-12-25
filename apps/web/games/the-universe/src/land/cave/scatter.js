import { Rng } from '../../sim/core.js';
import { apart, dot, unit } from '../vectors.js';

const LAMP_COUNT = 3;
const ODD_ONE = 0.82;

const SURFACES = {
  ceiling: (lean) => lean < -0.55,
  wall: (lean) => Math.abs(lean) < 0.5,
  floor: (lean) => lean > 0.8,
  rock: (lean) => Math.abs(lean) < 0.7,
  any: () => true,
};

const WANTED = {
  spike: { on: 'ceiling', count: 300, apart: 2.1, sizes: [0.7, 3.6] },
  stump: { on: 'floor', count: 130, apart: 3.4, sizes: [0.4, 1.9] },
  rubble: { on: 'floor', count: 130, apart: 2.6, sizes: [0.25, 1.15] },
};

const LAMPS = {
  crystal: { crystal: { on: 'any', count: 78, apart: 9, sizes: [0.8, 3.1], power: 1.5 } },
  ice: {
    crystal: { on: 'any', count: 60, apart: 10, sizes: [0.8, 3.4], power: 0.95 },
    spike: { on: 'ceiling', count: 420, apart: 1.7, sizes: [0.8, 4.4] },
  },
  glow: {
    mushroom: { on: 'floor', count: 150, apart: 3.1, sizes: [0.5, 2.6], power: 0.75 },
    shelf: { on: 'wall', count: 80, apart: 5, sizes: [0.8, 2.3], power: 0.5 },
  },
  lava: { crystal: { on: 'any', count: 46, apart: 12, sizes: [0.6, 2.2], power: 0.9 } },
};

function pickSpots({ skin, plan, random }, { on, count, apart: gap, sizes }, taken) {
  const isFit = SURFACES[on];
  const spots = [];
  const total = skin.places.length / 3;

  for (let i = 0; i < count * 45 && spots.length < count; i++) {
    const id = random.int(total) * 3;
    const at = Array.from(skin.places.subarray(id, id + 3));
    const out = Array.from(skin.normals.subarray(id, id + 3));
    const up = unit(at);
    const isGood =
      isFit(dot(out, up)) &&
      skin.depths[id / 3] > 5 &&
      !(plan.pool && dot(out, up) > 0.5 && apart(at, plan.pool.at) < plan.pool.wide) &&
      taken.every((spot) => apart(spot.at, at) > gap);
    if (isGood) {
      const small = random.next() ** 1.8;
      const spot = {
        at,
        out,
        size: sizes[0] + (sizes[1] - sizes[0]) * small,
        turn: random.range(0, Math.PI * 2),
        shade: random.next(),
      };
      spots.push(spot);
      taken.push(spot);
    }
  }

  return spots;
}

// one light to a room, with a few of the next one, so each place in a cave has a look of its own
function lampOf({ rooms }, { at, shade }) {
  const far = rooms.map((room) => apart(room.at, at) - room.wide);
  const near = far.indexOf(Math.min(...far));

  return (near + (shade > ODD_ONE ? 1 : 0)) % LAMP_COUNT;
}

export function scatterDecor(plan, skin) {
  const random = new Rng(plan.seed, 77);
  const place = { skin, plan, random };
  const wanted = { ...WANTED, ...LAMPS[plan.theme.kind] };

  return Object.fromEntries(
    Object.entries(wanted).map(([kind, wish]) => [
      kind,
      pickSpots(place, wish, []).map((spot) => ({ ...spot, lamp: lampOf(plan, spot) })),
    ]),
  );
}

export const powerOf = (theme, kind) => LAMPS[theme.kind][kind]?.power ?? 0;
