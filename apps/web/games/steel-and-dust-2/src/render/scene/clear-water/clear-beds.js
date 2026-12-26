import { waterAt } from '../../../data/missions/moats.js';
import { groundAt } from '../../../data/missions/terrain.js';

// the road past its last zone
const PAST = 160;
// the top of a bed is seen through its water this far down, and then the ground is cut
const LIP = 3;

const over = ({ from, to }, x) => x >= from && x < to;

// the row the water standing at `row` lies on at x: the ground under it, a hollow's floor, or
// Infinity where it is open to the foot of the screen; null where a wall or the road stands in it
export function bedAt({ terrain, hollows }, x, row) {
  if (waterAt(terrain, x)) {
    return Infinity;
  }

  const ground = groundAt(terrain, x);
  if (ground > row) {
    return ground;
  }

  return hollows.find((one) => over(one, x) && row > one.bottom && row <= one.floor)?.floor ?? null;
}

// the underside of what stands in the water at x, where that is hollow under the line; Infinity where
// it goes down to its foot
export function sillAt({ hollows }, x, row) {
  const under = hollows.filter((one) => over(one, x) && one.bottom > row);

  return Math.min(Infinity, ...under.map(({ bottom }) => bottom));
}

function bedsOf(scene, { from, to, row }) {
  return Array.from({ length: to - from }, (_, i) => bedAt(scene, from + i, row));
}

function lastBeds(beds) {
  let last = null;

  return beds.map((bed) => (last = bed ?? last));
}

// how far down a column is looked into: to its bed, or, where a pillar or a causeway stands in the
// water, to the shallower of the beds beside it; null in the walls the water ends against
function seenDown(beds) {
  const before = lastBeds(beds);
  const after = lastBeds([...beds].reverse()).reverse();

  return beds.map((bed, i) =>
    before[i] === null || after[i] === null ? null : (bed ?? Math.min(before[i], after[i])),
  );
}

export function stretched(columns, from) {
  const stretches = [];
  columns.forEach((column, i) => {
    const last = stretches[stretches.length - 1];
    const x = from + i;
    if (column && last?.to === x && Object.keys(column).every((key) => column[key] === last[key])) {
      last.to = x + 1;
    } else if (column) {
      stretches.push({ from: x, to: x + 1, ...column });
    }
  });

  return stretches;
}

// where the line meets a wall, `side` the way the water lies from it
function edgesOf(beds, { from, isWall }) {
  const walls = [isWall(from - 1), ...beds.map((bed) => bed === null), isWall(from + beds.length)];

  return walls.flatMap((wall, i) =>
    i > 0 && wall !== walls[i - 1] ? [{ x: from + i - 1, side: wall ? -1 : 1 }] : [],
  );
}

const spanOf = (flood, zone) => ({
  from: Math.max(0, Math.floor(flood.from)),
  to: Math.min(zone.right + PAST, Math.ceil(flood.to)),
});

// before a wall or a pillar the light falls on its face, as far down as it goes
const standing = (scene, { bed, x, row }) =>
  bed === null ? { stands: true, sill: sillAt(scene, x, row) } : { stands: false, sill: Infinity };

const ownWaterOf = ({ terrain }, { zone }) =>
  terrain.floods.find((one) => !one.basin && one.zone === zone);

function footOf(scene, basin, seen) {
  if (basin.within) {
    return Math.round(ownWaterOf(scene, basin).level);
  }

  return basin.over ? Infinity : seen + LIP;
}

// where a basin's sheet lies: from the line down to `foot`, `bed` the ground the light falls on
// there, and `stands` where it is before a pillar's face
function coverOf(scene, basin) {
  const row = Math.round(basin.level);
  const { from, to } = spanOf(basin, scene.zone);
  const beds = bedsOf(scene, { from, to, row });
  const columns = seenDown(beds).map(
    (seen, i) =>
      (basin.over || seen !== null) && {
        top: row,
        foot: footOf(scene, basin, seen),
        bed: beds[i],
        ...standing(scene, { bed: beds[i], x: from + i, row }),
      },
  );
  const isWall = (x) => bedAt(scene, x, row) === null;

  return {
    ...{ from, to, row },
    stretches: stretched(columns, from),
    edges: edgesOf(beds, { from, isWall }),
  };
}

// a zone's own water lies before the whole road, but where a basin is it begins under that: under
// its bed, or not at all
function columnUnder(scene, basins, { x, row, bed }) {
  const basin = basins.find((one) => over(one, x));
  const cover = basin?.stretches.find((one) => over(one, x));
  const top = Math.max(row, cover?.foot ?? basin?.row ?? row);

  return top === Infinity
    ? null
    : { top, foot: Infinity, bed, ...standing(scene, { bed, x, row }) };
}

function openOf(scene, flood, basins) {
  const row = Math.round(flood.level);
  const { from, to } = spanOf(flood, scene.zone);
  const beds = bedsOf(scene, { from, to, row });
  const columns = beds.map((bed, i) => columnUnder(scene, basins, { x: from + i, row, bed }));
  const isLine = (x) => columns[x - from]?.top === row;
  const edges = edgesOf(beds, { from, isWall: () => false });

  return {
    row,
    stretches: stretched(columns, from),
    edges: flood.still ? [] : edges.filter(({ x }) => isLine(x) && isLine(x - 1)),
  };
}

const known = new WeakMap();

function remembered(flood, { key, terrain }, find) {
  const last = known.get(flood);
  if (last?.key === key && last.terrain === terrain) {
    return last.plan;
  }

  const plan = find();
  known.set(flood, { key, terrain, plan });

  return plan;
}

function sceneFor(flood, { terrain, mission }) {
  const zone = mission.zones[flood.zone];

  return { terrain, zone, hollows: zone.tiles?.hollows ?? [] };
}

function planBasin(basin, place) {
  const { terrain } = place;
  const key = Math.round(basin.level);

  return remembered(basin, { key, terrain }, () => coverOf(sceneFor(basin, place), basin));
}

// where a water's sheet lies before the road, in stretches of the same depth, and the edges its line
// laps at; what stands in it changes only as a level does, so it is looked for once for each
export function planOf(flood, place) {
  if (flood.basin) {
    return planBasin(flood, place);
  }

  const { terrain } = place;
  const basins = terrain.floods.filter(
    (one) => one.basin && !one.within && one.zone === flood.zone,
  );
  const key = [flood, ...basins].map(({ level, from }) => `${from}:${Math.round(level)}`).join();

  return remembered(flood, { key, terrain }, () =>
    openOf(
      sceneFor(flood, place),
      flood,
      basins.map((basin) => planBasin(basin, place)),
    ),
  );
}
