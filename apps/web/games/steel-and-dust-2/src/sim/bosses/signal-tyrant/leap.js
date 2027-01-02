import { LEAP, LEAP_AT } from '../../../data/enemies/signal-tyrant-beats.js';
import { LEAP_HIT } from '../../../data/enemies/signal-tyrant-hits.js';
import { heroNear, heroesOf, inFight } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { releaseWave } from '../../hazards/signal-tyrant-wave.js';
import { columnOver } from '../duel-dust.js';
import { strikeHeroes } from '../strike-heroes.js';
import { passes, shareOf } from './duel.js';
import { pound } from './dust.js';
import { faceHero, keepInside, rowAt, standOnFloor } from './place.js';
import { isOnSlab, tipSlab } from './slab.js';
import { atRest } from './stand.js';

// so far over the floor all of him is out of the picture
const SKY = 210;
const WAVES_APART = 26;
const STRIKES_FOR = 4;
const STAYS = 24;
const FOLLOWS = 4.2;

// with two heroes he leaps on the one he does not look at
function preyOf(game, boss) {
  const standing = heroesOf(game).filter(inFight);

  return standing.length > 1
    ? standing.find((hero) => hero !== heroNear(game, boss.x))
    : heroNear(game, boss.x);
}

function follow(game, boss, act) {
  const prey = preyOf(game, boss);
  act.x ??= boss.x;
  const gap = keepInside(boss.duel, prey.x) - act.x;
  act.x += Math.sign(gap) * Math.min(Math.abs(gap), FOLLOWS);
  act.floor = rowAt(game, act.x);
}

function goUp(game, boss, act) {
  if (passes(act, LEAP.jumps)) {
    pound(game, { x: boss.x, floor: boss.y }, { half: 30, force: 3 });
    game.io.sfx('tyrantLeaps', false, { x: boss.x });
  }

  boss.duel.above = SKY * shareOf(act, LEAP.jumps, LEAP.gone) ** 1.4;
}

function comeDown(game, boss, act) {
  const { duel } = boss;
  boss.x = act.x;
  boss.y = act.floor;
  duel.above = SKY * (1 - shareOf(act, LEAP.falls, LEAP.lands));
  if (passes(act, LEAP.falls)) {
    faceHero(game, boss);
    game.io.sfx('tyrantFalls', false, { x: act.x });
  }
}

function strike(game, boss, act) {
  const { x, floor } = act;
  const area = columnOver(act, LEAP_AT);
  strikeHeroes(game, { area, x, direction: boss.facing, hit: LEAP_HIT, struck: act.struck });
  if (!passes(act, LEAP.lands)) {
    return;
  }

  pound(game, act, { half: LEAP_AT.half, force: 7 });
  game.io.sfx('tyrantLands', false, { x });
  if (isOnSlab(boss.duel.slab, x)) {
    tipSlab(boss.duel.slab, x < boss.duel.middle ? -1 : 1);
    startMove(game, boss, 'tyrantSlips');
    return;
  }

  releaseWave(game, { x: x - WAVES_APART, y: floor, direction: -1 });
  releaseWave(game, { x: x + WAVES_APART, y: floor, direction: 1 });
}

function poseOf(duel, { age }) {
  if (age < LEAP.jumps) {
    return ['leap', 0];
  }

  if (age < LEAP.lands) {
    return ['leap', 1];
  }

  return age < LEAP.lands + STAYS ? ['leap', 2] : atRest(duel);
}

export function playLeap(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  duel.pose = poseOf(duel, act);
  if (act.age < LEAP.jumps) {
    faceHero(game, boss);
    standOnFloor(game, boss);
  }

  if (act.age < LEAP.lock) {
    follow(game, boss, act);
  }

  if (act.age < LEAP.lands) {
    const share = shareOf(act, 0, LEAP.lands);
    duel.marks.push({ x: act.x, floor: act.floor, half: LEAP_AT.half, share });
  }

  if (act.age < LEAP.gone) {
    goUp(game, boss, act);
  } else if (act.age < LEAP.lands + 1) {
    comeDown(game, boss, act);
  } else {
    duel.above = 0;
  }

  if (act.age >= LEAP.lands && act.age < LEAP.lands + STRIKES_FOR) {
    strike(game, boss, act);
  }
}
