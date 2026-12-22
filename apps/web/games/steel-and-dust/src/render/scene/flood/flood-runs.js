import { VIEW_WIDTH } from '../../../config.js';
import { inFalls } from '../../../data/missions/flood-falls.js';
import { joinAt } from '../../../data/missions/floods.js';

// a shaken screen shows this much past its edges
const PAST = 8;
// the water behind what stands in it is seen this far over the line before it; a boat on a lake
// lies in a wider band of it
const LIFT = { flood: 3, lake: 10 };

const liftOf = (flood) => (flood?.lake ? LIFT.lake : LIFT.flood);

function stepAt(floods, flood, x) {
  const join = joinAt(floods, flood, x);
  if (!join) {
    return { row: Math.round(flood.level), lift: liftOf(flood), fall: 0 };
  }

  const drop = join.level - flood.level;
  const lift = liftOf(flood) + (liftOf(join.beyond ?? flood) - liftOf(flood)) * join.share;

  return {
    row: Math.round(flood.level + drop * join.share),
    lift: Math.round(lift),
    // which way the water runs down here, and how much of a run it is
    fall: (x < (flood.from + flood.to) / 2 ? -drop : drop) * (1 - Math.abs(join.along * 2 - 1)),
    // its waves stand where it goes down in falls, and do not run
    stands: Boolean(join.beyond) && inFalls(flood.level, join.level),
  };
}

function runsOf(floods, flood, { from, to }) {
  const runs = [];
  for (let x = from; x < to; x++) {
    const step = stepAt(floods, flood, x);
    const last = runs[runs.length - 1];
    if (last && last.row === step.row && last.lift === step.lift) {
      last.to = x + 1;
      last.fall = step.fall;
    } else {
      runs.push({ flood, from: x, to: x + 1, ...step });
    }
  }

  return runs;
}

const meetsIn = (floods, flood, { from, to }) =>
  joinAt(floods, flood, from) !== null || joinAt(floods, flood, to - 1) !== null;

function findRuns(floods, cameraX) {
  return floods.flatMap((flood) => {
    const from = Math.floor(Math.max(flood.from, cameraX - PAST));
    const to = Math.ceil(Math.min(flood.to, cameraX + VIEW_WIDTH + PAST));
    if (to <= from) {
      return [];
    }

    return meetsIn(floods, flood, { from, to })
      ? runsOf(floods, flood, { from, to })
      : [{ flood, from, to, ...stepAt(floods, flood, (from + to) / 2) }];
  });
}

const known = new WeakMap();

const isSame = (last, floods, cameraX) =>
  last?.cameraX === cameraX && floods.every(({ level }, i) => level === last.levels[i]);

// the water in view as level runs from left to right: one for a flood, and the steps its join with
// the next one runs down in. A flood wider than the screen meets others only past its ends. Every
// plane of a frame asks for the same runs, so the last ones found are kept
export function floodRuns({ floods }, cameraX) {
  if (!floods) {
    return [];
  }

  const last = known.get(floods);
  if (isSame(last, floods, cameraX)) {
    return last.runs;
  }

  const runs = findRuns(floods, cameraX);
  known.set(floods, { cameraX, levels: floods.map(({ level }) => level), runs });

  return runs;
}

export const onScreen = (run, cameraX) => ({ from: run.from - cameraX, to: run.to - cameraX });
