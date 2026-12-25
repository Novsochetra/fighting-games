import { Rng, hashInt } from '../../sim/core.js';
import { apart } from '../vectors.js';
import { digArch } from './arch.js';
import { NO_FLOOR, MOST_OPENINGS } from './cave-shape.js';
import { digMouths, digShaft } from './openings.js';
import { digRooms } from './rooms.js';
import { themeOf } from './theme.js';
import { doorOf, pairRooms, tubesAlong, windingPath } from './tunnels.js';

const TUNNEL = [3.7, 5.2];

const roomInWorld = (site, room) => ({
  ...room,
  at: site.place(room.x, room.y, room.high),
  up: site.aim(room.x, room.y),
});

function digTunnels(site, rooms, random) {
  return pairRooms(rooms).flatMap(({ from, to }) => {
    const wide = random.range(...TUNNEL);
    const [one, other] = [rooms[from], rooms[to]];
    const path = windingPath(site, doorOf(one, other, wide), doorOf(other, one, wide), { random });

    return tubesAlong(site, path);
  });
}

function poolIn(site, hall, spot) {
  const { x, y } = spot ?? hall;
  const share = Math.min(1, (hall.wide * 0.35) / (Math.hypot(x, y) || 1));
  const floor = hall.high - hall.floor;
  const [east, north] = [x * share, y * share];
  const wide = Math.min(13, hall.wide * 0.42);
  const basin = { x: east, y: north, wide, tall: 1.9, high: floor + 0.5, floor: NO_FLOOR };

  return {
    basin: roomInWorld(site, basin),
    pool: { at: site.place(east, north, floor - 0.45), up: site.aim(east, north), wide: wide + 3 },
  };
}

function columnsIn(site, room, { random, count, clear }) {
  const columns = [];
  for (let i = 0; i < count * 4 && columns.length < count; i++) {
    const turn = random.range(0, Math.PI * 2);
    const share = random.range(0.38, 0.74);
    const [x, y] = [Math.cos(turn) * share * room.wide, Math.sin(turn) * share * room.wide];
    const wide = random.range(1.5, 2.9);
    const isFree = clear.every((spot) => Math.hypot(spot.x - x, spot.y - y) > spot.wide + wide);
    if (isFree) {
      const low = room.high - room.floor - 1.5;
      const tall = room.tall * Math.sqrt(1 - share * share) + room.floor + 4;
      columns.push({
        from: site.place(room.x + x, room.y + y, low),
        up: site.aim(room.x + x, room.y + y),
        tall,
        wide,
      });
    }
  }

  return columns;
}

function heartOf(site, plan) {
  const reach = [...plan.rooms.map(({ at, wide }) => apart(at, site.middle) + wide)];
  plan.tubes.forEach(({ from }) => reach.push(apart(from, site.middle) + 20));

  return { middle: site.middle, reach: Math.max(...reach) + 12 };
}

function digWaysIn(site, dug, { random, pathAt, seaAboveTop, archRoad }) {
  const shaft = digShaft(site, dug[0], { random, pathAt, wide: random.range(4.6, 6) });
  const small = dug
    .slice(1, 3)
    .map((room) => digShaft(site, room, { random, pathAt, wide: 2.2, share: [0.2, 0.7] }));
  const mouths = digMouths(site, { rooms: dug, random, seaAboveTop });
  const arch = archRoad && digArch(site, archRoad, { random, rooms: dug, seaAboveTop });
  const holes = [...mouths, shaft, ...small].filter(Boolean);

  return {
    shaft,
    isOpen: mouths.length > 0 || !!shaft,
    tubes: [...holes.flatMap(({ tubes }) => tubes), ...(arch?.tubes ?? [])],
    openings: [...holes.map(({ opening }) => opening), ...(arch?.openings ?? [])].slice(
      0,
      MOST_OPENINGS,
    ),
  };
}

export function planCave(site, { id, seed, roads, seaAboveTop, planet, pathAt }) {
  const key = hashInt(seed, id, 907);
  const random = new Rng(key);
  const theme = themeOf(planet, random);

  const [archRoad, ...others] = roads.length > 1 ? roads : [null, ...roads];
  const dug = digRooms(site, { roads: others, random, seaAboveTop });
  const ways = dug.length && digWaysIn(site, dug, { random, pathAt, seaAboveTop, archRoad });
  if (!ways?.isOpen) {
    return null;
  }

  const { basin, pool } = poolIn(site, dug[0], ways.shaft?.spot);
  const clear = [{ ...site.readPlace(pool.at), wide: pool.wide }];
  const plan = {
    id,
    seed: key % 1e6,
    noise: seed % 1e6,
    theme,
    up: site.up,
    rooms: [...dug.map((room) => roomInWorld(site, room)), ...(theme.hasPool ? [basin] : [])],
    tubes: [...digTunnels(site, dug, random), ...ways.tubes],
    columns: dug.flatMap((room, i) =>
      columnsIn(site, room, { random, count: i ? 1 : 4, clear: i ? [] : clear }),
    ),
    openings: ways.openings,
    pool: theme.hasPool ? pool : null,
  };

  return { ...plan, ...heartOf(site, plan) };
}
