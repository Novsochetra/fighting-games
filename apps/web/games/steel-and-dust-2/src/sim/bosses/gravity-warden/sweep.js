import { SWEEP, SWEEP_AT } from '../../../data/enemies/gravity-warden-beats.js';
import { SWEEP_HIT } from '../../../data/enemies/gravity-warden-hits.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { groundAt } from '../../stage/terrain.js';
import { passes, shareOf } from './duel.js';
import { glideTo, keepInside, sideOf } from './place.js';
import { strikeHeroes } from '../strike-heroes.js';

// he sets out from this far off the hero, so the arm comes through the middle of its way
const FROM = 106;
const PASSES = 4;
const LEAVES = 14;
// he is slow to start, as heavy as he is: one who jumps as the arm sets off is over it in time
const GATHERS = 1.6;

function poseOf({ age }) {
  if (age < SWEEP.goes) {
    return ['sweep', 0];
  }

  if (age < SWEEP.goes + PASSES) {
    return ['sweep', 1];
  }

  return age < SWEEP.ends + LEAVES ? ['sweep', 2] : ['idle', 0];
}

function setOff(game, boss, act) {
  const { duel } = boss;
  const hero = heroNear(game, boss.x);
  act.side ??= sideOf(boss, hero.x, FROM);
  boss.facing = -act.side;
  const x = keepInside(duel, hero.x + act.side * FROM);
  glideTo(boss, { x, y: groundAt(game.terrain, hero.x) }, { share: 0.18, most: 5 });
  act.from = boss.x;
  act.to = keepInside(duel, boss.x + boss.facing * SWEEP_AT.slides);
}

function slide(boss, act) {
  const share = shareOf(act, SWEEP.goes, SWEEP.ends) ** GATHERS;
  boss.x = act.from + (act.to - act.from) * share;
}

function swing(game, boss, act) {
  const { ahead, half, low, high } = SWEEP_AT;
  const x = boss.x + boss.facing * ahead;
  const area = { x: x - half, y: boss.y - high, width: half * 2, height: high - low };
  strikeHeroes(game, { area, x, direction: boss.facing, hit: SWEEP_HIT, struck: act.struck });
}

export function playSweep(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  duel.pose = poseOf(act);
  if (act.age < SWEEP.lock) {
    setOff(game, boss, act);
  }

  if (passes(act, SWEEP.set)) {
    game.io.sfx('wardenLift', false, { x: boss.x });
  }

  if (act.age < SWEEP.goes) {
    const to = act.to + boss.facing * (SWEEP_AT.ahead + SWEEP_AT.half);
    const y = boss.y - (SWEEP_AT.low + SWEEP_AT.high) / 2;
    duel.mood = 'sign';
    duel.line = { from: boss.x, to, y, share: shareOf(act, 0, SWEEP.goes) };
  }

  if (passes(act, SWEEP.goes)) {
    game.io.sfx('wardenSweep', false, { x: boss.x });
    shake(game, 3, 16);
  }

  if (act.age >= SWEEP.goes && act.age < SWEEP.ends) {
    slide(boss, act);
    if (act.age >= SWEEP.goes + PASSES) {
      swing(game, boss, act);
    }
  }
}
