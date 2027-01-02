import { TURN, WAIT, WALK } from '../../../data/enemies/pressure-king-beats.js';
import { smoothstep } from '../../../lib/math.js';
import { passes } from '../duel-acts.js';
import { facingHero, floorAt, nearestStand } from './place.js';
import { pound, puff } from './dust.js';

// each of his feet stays where it came down: he leans on a little before it lifts, and comes to rest over the next
const LEANS = { from: 5, most: 5 };
const SETTLES = { within: 6, most: 7 };
const STEPS = [
  ['idle', 0],
  ['walk', 0],
  ['walk', 1],
  ['idle', 0],
];
// ahead of him as it comes down, and how hard: a heel, then the whole foot
const LANDS = [null, null, { ahead: 46, force: 2 }, { ahead: 32, force: 3 }];
const BREATHES = 27;
// with plates gone he leaks
const LEAKS_EVERY = 32;

const swapsBy = (age) => WALK.swaps.filter((swap) => age >= swap).length;

// how far on he is drawn from where his feet say he is
function leanAt(age, step) {
  const since = age - (WALK.swaps[step - 1] ?? -Infinity);
  const until = (WALK.swaps[step] ?? Infinity) - age;
  const settling = -SETTLES.most * (1 - smoothstep(since / SETTLES.within));
  const leaning = LEANS.most * smoothstep(1 - until / LEANS.from);

  return step === 0 ? leaning : settling + leaning;
}

// a pace back is a pace on, played from its end
export function paceAt(age, isBack) {
  const last = STEPS.length - 1;
  const step = swapsBy(age);
  const at = isBack ? last - step : step;

  return { step, pose: STEPS[at], far: isBack ? WALK.at[last] - WALK.at[at] : WALK.at[at] };
}

function setFootDown(game, boss, { step, way }) {
  const lands = LANDS[step];
  if (!lands) {
    game.io.sfx('kingServo', false, { x: boss.x });
    return;
  }

  pound(game, { x: boss.x + way * lands.ahead, floor: boss.y }, { half: 20, force: lands.force });
  game.io.sfx('kingStep', false, { x: boss.x, vol: lands.force / 3 });
}

export function playWalk(game, boss, act) {
  const { duel } = boss;
  act.from ??= boss.x;
  act.to ??= duel.goes?.x ?? boss.x;
  const way = Math.sign(act.to - act.from) || boss.facing;
  const { step, pose, far } = paceAt(act.age, way !== boss.facing);
  boss.x = act.from + way * far;
  duel.pose = pose;
  duel.aside = way * leanAt(act.age, step);
  if (WALK.swaps.some((swap) => passes(act, swap))) {
    setFootDown(game, boss, { step, way });
  }
}

// he lifts one foot and comes down on it the other way round
export function playTurn(game, boss, act) {
  boss.duel.pose = ['walk', 0];
  if (passes(act, TURN.turns)) {
    boss.facing = -boss.facing;
    game.io.sfx('kingServo', false, { x: boss.x });
  }

  if (passes(act, TURN.over - 1)) {
    pound(game, { x: boss.x + boss.facing * 32, floor: boss.y }, { half: 20, force: 2 });
    game.io.sfx('kingStep', false, { x: boss.x, vol: 0.7 });
  }
}

export const breathe = ({ time }) => ['idle', Math.floor(time / BREATHES) % 2];

// a breath between two moves, his eyes on the nearer hero
export function playWait(game, boss, act) {
  const { duel } = boss;
  if (act.age === 0) {
    boss.x = nearestStand(duel, boss.x);
    boss.y = floorAt(game, boss.x);
    act.isTurning = facingHero(game, boss) !== boss.facing;
  }

  if (duel.roused && Math.floor(act.age) % LEAKS_EVERY === 0) {
    puff(game, { x: boss.x - boss.facing * 38, y: boss.y - 92 });
  }

  duel.pose = act.isTurning && act.age < WAIT.stands ? ['walk', 0] : breathe(duel);
  if (act.isTurning && passes(act, WAIT.turns)) {
    boss.facing = -boss.facing;
    game.io.sfx('kingServo', false, { x: boss.x });
  }

  if (act.isTurning && passes(act, WAIT.stands)) {
    pound(game, { x: boss.x + boss.facing * 32, floor: boss.y }, { half: 20, force: 2 });
    game.io.sfx('kingStep', false, { x: boss.x, vol: 0.7 });
  }
}
