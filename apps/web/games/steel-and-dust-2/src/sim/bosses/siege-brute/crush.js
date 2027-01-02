import { CRUSH, CRUSH_AT } from '../../../data/enemies/siege-brute-beats.js';
import { CRUSH_HIT } from '../../../data/enemies/siege-brute-hits.js';
import { heroNear, heroesOf, inFight } from '../../coop/heroes.js';
import { releaseWave } from '../../hazards/siege-brute-wave.js';
import { columnOver } from '../duel-dust.js';
import { strikeHeroes } from '../strike-heroes.js';
import { passes, shareOf } from './duel.js';
import { kickUp, pound, smash } from './dust.js';
import { afterBlow } from './fist-poses.js';
import { faceHero, keepInside, rowUnder, standOnFloor } from './place.js';

// so far over the floor all of him is out of the picture
export const SKY = 230;
const WAVES_APART = 28;
const STRIKES_FOR = 4;
const FOLLOWS = 4;

// with two heroes he leaps on the one he does not look at, and stays with that one while he is in the air
function preyOf(game, boss, act) {
  if (!act.prey || !inFight(act.prey)) {
    const near = heroNear(game, boss.x);
    act.prey = heroesOf(game).find((hero) => hero !== near && inFight(hero)) ?? near;
  }

  return act.prey;
}

function follow(game, boss, act) {
  act.x ??= boss.x;
  const gap = keepInside(boss.duel, preyOf(game, boss, act).x) - act.x;
  act.x += Math.sign(gap) * Math.min(Math.abs(gap), FOLLOWS);
  act.floor = rowUnder(game, act.x);
}

function goUp(game, boss, act) {
  if (passes(act, CRUSH.jumps)) {
    pound(game, { x: boss.x, floor: boss.y }, { half: 30, force: 4 });
    kickUp(game, boss, 34);
    game.io.sfx('siegeJumps', false, { x: boss.x });
  }

  boss.duel.above = SKY * shareOf(act, CRUSH.jumps, CRUSH.gone) ** 1.4;
}

function comeDown(game, boss, act) {
  Object.assign(boss, { x: act.x, y: act.floor });
  boss.duel.above = SKY * (1 - shareOf(act, CRUSH.falls, CRUSH.lands));
  if (passes(act, CRUSH.falls)) {
    faceHero(game, boss);
    game.io.sfx('siegeFalls', false, { x: act.x });
  }
}

export const crushBlow = (act) =>
  act.age >= CRUSH.lands && act.age < CRUSH.lands + STRIKES_FOR ? columnOver(act, CRUSH_AT) : null;

function strike(game, boss, { act, area }) {
  const { x, struck } = act;
  strikeHeroes(game, { area, x, direction: boss.facing, hit: CRUSH_HIT, struck });
  if (passes(act, CRUSH.lands)) {
    smash(game, act, { half: CRUSH_AT.half, force: 7 });
    game.io.sfx('siegeLands', false, { x });
    releaseWave(game, { x: x - WAVES_APART, direction: -1 });
    releaseWave(game, { x: x + WAVES_APART, direction: 1 });
  }
}

function poseOf(duel, { age }) {
  if (age < CRUSH.jumps) {
    return ['ram', 0];
  }

  return age < CRUSH.lands ? ['fall', 0] : afterBlow(duel, age - CRUSH.lands);
}

export function playCrush(game, boss, act) {
  const { duel } = boss;
  const { age } = act;
  act.struck ??= new Set();
  duel.pose = poseOf(duel, act);
  if (age < CRUSH.jumps) {
    faceHero(game, boss);
    standOnFloor(game, boss);
  }

  if (age < CRUSH.lock) {
    follow(game, boss, act);
  }

  if (age < CRUSH.lands) {
    const share = shareOf(act, 0, CRUSH.lands);
    duel.marks.push({ ...act, half: CRUSH_AT.half, share, isLoose: age < CRUSH.lock });
  }

  if (age < CRUSH.gone) {
    goUp(game, boss, act);
  } else if (age < CRUSH.lands + 1) {
    comeDown(game, boss, act);
  } else {
    duel.above = 0;
  }

  const area = crushBlow(act);
  if (area) {
    strike(game, boss, { act, area });
  }
}
