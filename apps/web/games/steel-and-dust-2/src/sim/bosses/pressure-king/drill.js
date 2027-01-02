import { DRILL, DRILL_AT } from '../../../data/enemies/pressure-king-beats.js';
import { DRILL_HIT } from '../../../data/enemies/pressure-king-hits.js';
import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { shake } from '../../fx/camera-fx.js';
import { passes, shareOf } from '../duel-acts.js';
import { strikeHeroes } from '../strike-heroes.js';
import { dockOf } from './duel.js';
import { bits, hotSparks, pound } from './dust.js';
import { standsOf } from './place.js';

const [READY_AHEAD] = KING_AT.drillReady;
const [RUNS_AHEAD] = KING_AT.drillRuns;
// he pushes off the foot he stands on, so this much of each bound he is over it before he leaves the floor
const PUSHES = { far: 17, until: 2 };
const LEAPS = 7;
const SPARKS_EVERY = 3;

const boundOf = ({ age }) => Math.floor((age - DRILL.goes) / DRILL.bound);

// on his feet for the first ticks of each bound, then in the air for the rest of it
function runOn(boss, act) {
  const { duel } = boss;
  const bound = boundOf(act);
  const since = act.age - DRILL.goes - bound * DRILL.bound;
  const long = Math.abs(act.to - act.from) / DRILL.bounds;
  const flown =
    Math.max(0, since - DRILL.lands - PUSHES.until) / (DRILL.bound - DRILL.lands - PUSHES.until);
  const isDown = since < DRILL.lands;
  const on = isDown ? 0 : PUSHES.far + (long - PUSHES.far) * flown;
  duel.pose = ['drill', isDown ? 0 : 1];
  duel.up = Math.round(LEAPS * 4 * flown * (1 - flown));
  boss.x = act.from + boss.facing * (bound * long + on);

  return boss.x + boss.facing * (isDown ? READY_AHEAD : RUNS_AHEAD);
}

function strike(game, boss, { tip, struck }) {
  const { back, tall } = DRILL_AT;
  const near = boss.x + boss.facing * back;
  strikeHeroes(game, {
    area: {
      ...{ x: Math.min(tip, near), y: boss.y - tall },
      ...{ width: Math.abs(tip - near), height: tall },
    },
    ...{ x: boss.x, direction: boss.facing, hit: DRILL_HIT, struck },
  });
}

// what he leaves in the air as he runs; the steam over his tanks is painted (pressure-king-strips.js)
function trail(game, boss, tip) {
  const { y, duel } = boss;
  hotSparks(game, { x: tip, y: y - KING_AT.drillRuns[1] - duel.up, count: 1, speed: 1.6 });
}

function crouch(game, boss, act) {
  const { duel } = boss;
  duel.pose = ['drill', 0];
  duel.spins = shareOf(act, 0, DRILL.goes);
  duel.burns = duel.spins;
  duel.aside = Math.floor(act.age / 2) % 2 ? boss.facing : 0;
  if (passes(act, DRILL.crouches)) {
    game.io.sfx('kingSpins', false, { x: boss.x });
  }

  if (act.age > DRILL.goes / 2 && Math.floor(act.age) % SPARKS_EVERY === 0) {
    const x = boss.x + boss.facing * READY_AHEAD;
    hotSparks(game, { x, y: boss.y - KING_AT.drillReady[1], count: 2, speed: 2 });
  }
}

function driveIn(game, boss) {
  const x = boss.x + boss.facing * KING_AT.drillStuck[0];
  boss.duel.pose = ['drill', 2];
  pound(game, { x, floor: boss.y }, { half: 14, force: 8 });
  bits(game, { x, y: boss.y - 6, count: 16, spread: 10, up: 5 });
  hotSparks(game, { x, y: boss.y - 8, count: 24, speed: 4 });
  game.io.sfx('kingDrives', false, { x });
}

// the floor he will run over heats up from him to the wall, and cools behind him as he goes
function heatFloor(boss, act, stops) {
  const { duel } = boss;
  const from = act.from + boss.facing * READY_AHEAD;
  const to = boss.facing < 0 ? duel.left : duel.right;
  const cools = shareOf(act, DRILL.goes, stops);
  duel.run = {
    ...{ from, to, floor: boss.y, dock: dockOf(boss) },
    ...{ start: cools > 0 ? to : from, share: shareOf(act, 0, DRILL.goes), cools },
  };
}

export function playDrillRun(game, boss, act) {
  const { duel } = boss;
  act.from ??= boss.x;
  act.to ??= boss.facing < 0 ? standsOf(duel)[0] : standsOf(duel)[2];
  act.struck ??= new Set();
  const stops = DRILL.goes + DRILL.bound * DRILL.bounds;
  heatFloor(boss, act, stops);
  if (act.age < DRILL.goes) {
    crouch(game, boss, act);
    return;
  }

  if (act.age < stops) {
    const before = boundOf({ age: act.last });
    const tip = runOn(boss, act);
    duel.spins = 1;
    duel.burns = 1;
    strike(game, boss, { tip, struck: act.struck });
    trail(game, boss, tip);
    if (boundOf(act) !== before) {
      pound(game, { x: boss.x + boss.facing * 30, floor: boss.y }, { half: 20, force: 4 });
      game.io.sfx('kingBounds', false, { x: boss.x });
    }

    return;
  }

  boss.x = act.to;
  if (passes(act, stops)) {
    shake(game, 8, 26);
    driveIn(game, boss);
  }

  duel.pose = ['drill', 2];
}
