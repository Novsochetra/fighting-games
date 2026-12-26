import { FALSE_NAGA_POINTS } from '../../data/enemies/false-naga-sheet.js';
import { FALSE_NAGA_SWIMS } from '../../data/enemies/moves/false-naga-swims.js';
import { comesUp } from '../../data/enemies/moves/false-naga-shows.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { stonesOf } from './false-naga-bank.js';
import { breakUp } from './false-naga-breaks.js';
import { LIGHTS_OUT } from './false-naga-end-frames.js';
import { FALSE_NAGA_FREES, goTo } from './false-naga-freed.js';
import { across, closePlace } from './false-naga-places.js';
import { leapOver } from './false-naga-leap.js';
import { falseNagaPoint, pointOn } from './false-naga-points.js';
import { leanOn } from './false-naga-rest.js';
import { UNDER, poolOf, sinkTo } from './false-naga-swim.js';
import { depthAt } from './false-naga-timeline.js';
import { blowOff } from './false-naga-vents.js';

const COMES_UP = { depth: comesUp(0), until: 34 };
const JOLTS_FOR = 62;
const DARKENS_FOR = 46;
const FALLS = { strikes: 14, settles: 22, lasts: 28 };
const LIES = { steamsAt: 4, lasts: 34 };
const ROOM_FROM = 90;

function finishLeap(game, boss) {
  boss.moveTime++;
  leapOver(game, boss, FALSE_NAGA_SWIMS.poolLeap, boss.moveTime);
  if (!poolOf(boss).leap) {
    boss.x = closePlace(game, boss.x);
    goTo(boss, 'falseNagaComesUp');
  }
}

// on its way under it comes up again from where it is
const ticksTo = (sunk) => {
  const ticks = Array.from({ length: COMES_UP.until }, (_, time) => time);

  return ticks.find((time) => depthAt(COMES_UP.depth, time) <= sunk);
};

function falseNagaStops(game, boss) {
  const pool = poolOf(boss);
  if (pool.leap) {
    finishLeap(game, boss);
    return;
  }

  if (pool.sunk < UNDER / 2) {
    goTo(boss, 'falseNagaJolts');
    return;
  }

  goTo(boss, 'falseNagaComesUp');
  boss.yielding.time = ticksTo(pool.sunk);
}

function falseNagaComesUp(game, boss, { time }) {
  sinkTo(game, boss, COMES_UP, time);
  if (time >= COMES_UP.until) {
    goTo(boss, 'falseNagaJolts');
  }
}

// it falls the way it faces. Only at its left place, turned to the end of the stones there, is there no
// room for its head: it comes about once, its hood shut, before it breaks
function makeRoomForHead(game, boss) {
  if (boss.facing < 0 && boss.x < across(game, ROOM_FROM)) {
    boss.facing = 1;
  }
}

function falseNagaJolts(game, boss, { time }) {
  leanOn(game, boss);
  if (time === 1) {
    makeRoomForHead(game, boss);
  }

  breakUp(game, boss, time);
  if (time >= JOLTS_FOR) {
    goTo(boss, 'falseNagaDarkens');
  }
}

function falseNagaDarkens(game, boss, { time }) {
  leanOn(game, boss);
  if (LIGHTS_OUT.includes(time)) {
    game.io.sfx('falseNagaGoesOut', false, { x: boss.x });
  }

  if (time >= DARKENS_FOR) {
    goTo(boss, 'falseNagaFalls');
  }
}

function strikeStones(game, boss) {
  const { x } = falseNagaPoint(boss, 'headAtEnd');
  addDust(game, { x, y: stonesOf(game, boss).row, count: 10 });
  shake(game, 5, 18);
  game.io.sfx('falseNagaFalls', false, { x });
}

function settleDown(game, boss) {
  const { x } = pointOn(boss, FALSE_NAGA_POINTS.vents[0]);
  addDust(game, { x, y: stonesOf(game, boss).row, count: 5 });
  game.io.sfx('falseNagaPlate', false, { x, vol: 0.7 });
}

function falseNagaFalls(game, boss, { time }) {
  leanOn(game, boss);
  if (time === FALLS.strikes) {
    strikeStones(game, boss);
  }

  if (time === FALLS.settles) {
    settleDown(game, boss);
  }

  if (time >= FALLS.lasts) {
    goTo(boss, 'falseNagaLies');
  }
}

function falseNagaLies(game, boss, { time }) {
  leanOn(game, boss);
  if (time === LIES.steamsAt) {
    blowOff(game, pointOn(boss, FALSE_NAGA_POINTS.vents[1]), boss.facing, 'back');
    game.io.sfx('falseNagaSteam', false, { x: boss.x, vol: 0.5 });
  }

  if (time >= LIES.lasts) {
    goTo(boss, 'falseNagaSlides');
  }
}

// it is a machine: it does not bow as the others who yield do, it breaks
export const FALSE_NAGA_END = {
  falseNagaStops,
  falseNagaComesUp,
  falseNagaJolts,
  falseNagaDarkens,
  falseNagaFalls,
  falseNagaLies,
  ...FALSE_NAGA_FREES,
};
