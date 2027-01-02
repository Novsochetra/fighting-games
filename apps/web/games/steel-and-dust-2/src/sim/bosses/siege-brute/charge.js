import { CHARGE, RUN_AT } from '../../../data/enemies/siege-brute-beats.js';
import { RUN_HIT } from '../../../data/enemies/siege-brute-hits.js';
import { shake } from '../../fx/camera-fx.js';
import { columnOver } from '../duel-dust.js';
import { strikeHeroes } from '../strike-heroes.js';
import { passes, shareOf } from './duel.js';
import { kickUp, pound, showFx, smoke, vent } from './dust.js';
import { faceHero, keepInside, standOnFloor } from './place.js';

const LOCKS = 30;
const AHEAD = 22;
const TREADS_EVERY = 9;
const PICKS_UP = 8;

function getReady(game, boss, act) {
  const { duel } = boss;
  if (act.age < LOCKS) {
    faceHero(game, boss);
  }

  duel.pose = ['ram', 0];
  duel.shivers = act.age > CHARGE.smokes ? 1 : 0;
  smoke(game, boss);
  if (passes(act, CHARGE.smokes)) {
    game.io.sfx('siegeRuns', false, { x: boss.x });
  }

  if (passes(act, CHARGE.vents)) {
    vent(game, boss);
  }

  const to = keepInside(duel, boss.x + boss.facing * 400);
  const share = shareOf(act, 0, CHARGE.runs);
  const half = Math.max(RUN_AT.half, Math.abs(to - boss.x) / 2);
  const isLoose = act.age < LOCKS;
  duel.marks.push({ x: (boss.x + to) / 2, floor: boss.y, half, share, isLoose });
  act.to = to;
}

function tread(game, boss, act) {
  if (act.ran % TREADS_EVERY === 1) {
    const heel = { x: boss.x - boss.facing * 30, y: boss.y + 1 };
    showFx(game, { sprite: 'siegeDust', ...heel, direction: -boss.facing });
    shake(game, 2, 6);
    game.io.sfx('siegeStep', false, { x: boss.x });
  }
}

export const chargeBlow = ({ x, y, facing }, { age, hasCome }) =>
  age >= CHARGE.runs && !hasCome ? columnOver({ x: x + facing * AHEAD, floor: y }, RUN_AT) : null;

function run(game, boss, act) {
  const gap = act.to - boss.x;
  act.ran = (act.ran ?? 0) + 1;
  const speed = RUN_AT.speed * Math.min(1, act.ran / PICKS_UP);
  boss.x += Math.sign(gap) * Math.min(speed, Math.abs(gap));
  boss.duel.pose = ['ram', 1];
  tread(game, boss, act);

  const x = boss.x + boss.facing * AHEAD;
  const area = chargeBlow(boss, act);
  strikeHeroes(game, { area, x, direction: boss.facing, hit: RUN_HIT, struck: act.struck });
  if (Math.abs(act.to - boss.x) < 1) {
    act.hasCome = true;
    pound(game, { x: boss.x + boss.facing * 40, floor: boss.y }, { half: 20, force: 5 });
    kickUp(game, boss, 44);
    game.io.sfx('siegeStops', false, { x: boss.x });
  }
}

export function playCharge(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  standOnFloor(game, boss);
  if (passes(act, CHARGE.runs)) {
    kickUp(game, boss, 40);
  }

  if (act.age < CHARGE.runs) {
    getReady(game, boss, act);
    return;
  }

  if (act.hasCome) {
    duel.pose = ['ram', 0];
    // he has to get his breath back at once, and that is his rest as well
    act.over = act.age;
    duel.sinceRest = 0;
    return;
  }

  run(game, boss, act);
}
