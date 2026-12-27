// the highest step dust rolls up over, the least that is an edge to it, and how deep a floor may lie for it to go on there
const CLIMBS = 16;
const EDGE = 4;
const LANDS_ON = 26;
// how a low cloud ends at an edge: px by px past it, how much of it is left over its foot, and how far that hangs
const NOSE = [9, 8, 6, 5, 3, 2].map((tall, out) => ({ tall, hangs: [0, 0, 1, 1, 2, 3][out] }));
// how it begins again on the floor below: so much more of it for each px
const SWELLS = 0.9;
const WHOLE = 14;
// a cloud over this many px high is one body, which leans over a step so many px for each px it goes on
const LOW = 24;
const LEANS = 1.25;

const toward = (shift, aim) =>
  aim > shift ? Math.min(aim, shift + LEANS) : Math.max(aim, shift - LEANS);

// the levels one side of it comes to: `edge` where one ends in the air, with the floor under that (`drop`)
function levelsOf(floorAt, { x, y, way, first, reach }) {
  const levels = [{ from: first, level: y }];
  let level = y;
  let out = first;
  for (; out < reach; out++) {
    const floor = floorAt(x + way * out, level - CLIMBS);
    const last = levels[levels.length - 1];
    if (level - floor > CLIMBS) {
      break;
    }

    if (floor - level >= EDGE) {
      Object.assign(last, { edge: out, drop: floor - level });
    }

    if (floor - level > LANDS_ON) {
      break;
    }

    if (floor !== level) {
      last.to = out;
      levels.push({ from: out, level: floor, below: floor - level >= EDGE });
      level = floor;
    }
  }

  levels[levels.length - 1].to ??= out;

  return levels;
}

function lowColumns({ from, to, level, below, edge }, { y, way }) {
  const shift = level - y;
  const columns = [];
  for (let out = from; out < to; out++) {
    const swells = below ? 1 + (out - from) * SWELLS : WHOLE;
    columns.push({
      at: way * out,
      shift,
      floor: shift,
      tall: swells < WHOLE ? Math.floor(swells) : undefined,
    });
  }

  const nose = edge === undefined ? [] : NOSE;
  nose.forEach(({ tall, hangs }, past) =>
    columns.push({ at: way * (edge + past), shift: shift + hangs, floor: shift + hangs, tall }),
  );

  return columns;
}

function leaningColumns(levels, { y, way }) {
  const columns = [];
  let shift = 0;
  for (const { from, to, level, edge } of levels) {
    for (let out = from; out < to; out++) {
      shift = toward(shift, level - y);
      columns.push({ at: way * out, shift: Math.round(shift), floor: level - y });
    }

    const ends = edge !== undefined && edge === levels[levels.length - 1].to;
    for (let past = 0; ends && past < WHOLE; past++) {
      const hangs = Math.round((past * LEANS) / 2);
      columns.push({ at: way * (edge + past), shift: level - y + hangs, floor: level - y + 2 });
    }
  }

  return columns;
}

function addToRun(runs, { at, ...how }) {
  const last = runs[runs.length - 1];
  const same = last && ['shift', 'floor', 'tall'].every((key) => last[key] === how[key]);
  if (same && last.to === at) {
    last.to = at + 1;
  } else {
    runs.push({ from: at, to: at + 1, ...how });
  }
}

const bothWays = (floorAt, { x, y, reach }) =>
  [
    { way: -1, first: 1 },
    { way: 1, first: 0 },
  ].map((side) => ({
    side: { ...side, y },
    levels: levelsOf(floorAt, { ...side, x: Math.round(x), y, reach }),
  }));

// how a cloud of dust that rolls out to both sides of (`x`, `y`) lies on an uneven floor: runs of columns from its
// middle, how far each is moved down, the row nothing of it goes under and how much of it is seen over that (`tall`, all
// of it when left out). It climbs a low step and ends at a wall. A low one ends round over an edge and begins again on the
// floor below, with nothing on the face between; one that is `high` is one body and leans over.
export function dustRuns(floorAt, { high = 0, ...spot }) {
  const runs = [];
  for (const { side, levels } of bothWays(floorAt, spot)) {
    const columns =
      high > LOW
        ? leaningColumns(levels, side)
        : levels.flatMap((level) => lowColumns(level, side));
    const inOrder = side.way < 0 ? columns.reverse() : columns;
    inOrder.forEach((column) => addToRun(runs, column));
  }

  return runs;
}

// the edges it runs out over: how far from its middle, which way, and how far under it the next floor lies
export const dustEdges = (floorAt, spot) =>
  bothWays(floorAt, spot).flatMap(({ side, levels }) =>
    levels
      .filter(({ edge }) => edge !== undefined)
      .map(({ edge, drop, level }) => ({ at: side.way * edge, way: side.way, y: level, drop })),
  );
