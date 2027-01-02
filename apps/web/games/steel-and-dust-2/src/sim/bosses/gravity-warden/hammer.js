import { HAMMER, HAMMER_AT, TWIN, TWIN_AT } from '../../../data/enemies/gravity-warden-beats.js';
import { HAMMER_HIT, TWIN_HIT } from '../../../data/enemies/gravity-warden-hits.js';
import { heroNear } from '../../coop/heroes.js';
import { releaseWave } from '../../hazards/gravity-warden-wave.js';
import { throwStones } from '../../hazards/gravity-warden-stones.js';
import { inside, passes, shareOf } from './duel.js';
import { aimAt, glideTo } from './place.js';
import { columnOver, pound } from './dust.js';
import { strikeHeroes } from '../strike-heroes.js';

// he draws himself up over the mark, and all of him comes down with the blow
const DRAWS_UP = 10;
const STRIKES_FOR = 3;
const STANDS = 16;
const LEAVES = 24;
const STONES_APART = [0, 64, -64, 128, -128];
const STONES = 4;

function poseOf(strip, { up, falls, lands }, { age }) {
  if (age < up) {
    return [strip, 0];
  }

  if (age < falls) {
    return [strip, 1];
  }

  if (age < lands) {
    return [strip, 2];
  }

  if (age < lands + STANDS) {
    return [strip, 3];
  }

  return age < lands + LEAVES ? [strip, 0] : ['idle', 0];
}

function comeDown(game, boss, act, { beats, at, hit, sound }) {
  const { x, floor } = act;
  if (passes(act, beats.lands)) {
    boss.y = floor;
    pound(game, act, { half: at.half, force: hit === TWIN_HIT ? 7 : 5 });
    game.io.sfx(sound, false, { x });
  }

  if (act.age >= beats.lands && act.age < beats.lands + STRIKES_FOR) {
    strikeHeroes(game, {
      area: columnOver(act, at),
      x,
      direction: boss.facing,
      hit,
      struck: act.struck,
    });
  }
}

function strikeDown(game, boss, act, { strip, beats, ...blow }) {
  const { duel } = boss;
  act.struck ??= new Set();
  duel.pose = poseOf(strip, beats, act);
  if (act.age < beats.lock) {
    aimAt(game, boss, act, { ahead: blow.at.ahead, lift: DRAWS_UP });
  } else if (act.age < beats.lands) {
    const lift = act.age < beats.falls ? DRAWS_UP : 0;
    glideTo(boss, { y: act.floor - lift }, { share: 0.5, most: 5 });
  }

  if (passes(act, beats.up)) {
    game.io.sfx('wardenLift', false, { x: boss.x });
  }

  if (act.age < beats.lands) {
    const share = shareOf(act, 0, beats.lands);
    duel.mood = 'sign';
    duel.marks.push({ x: act.x, floor: act.floor, half: blow.at.half, share });
  }

  comeDown(game, boss, act, { beats, ...blow });
}

const ONE = { strip: 'hammer', beats: HAMMER, at: HAMMER_AT, hit: HAMMER_HIT, sound: 'wardenSlam' };
const BOTH = { strip: 'twin', beats: TWIN, at: TWIN_AT, hit: TWIN_HIT, sound: 'wardenTwinSlam' };

export function playHammer(game, boss, act) {
  strikeDown(game, boss, act, ONE);
  if (passes(act, HAMMER.lands)) {
    releaseWave(game, { x: act.x + boss.facing * 14, y: act.floor, direction: boss.facing });
  }
}

// what jumps out of the floor comes down where the hero stood and on both sides of there, a gap between
function spotsFor(game, boss) {
  const { duel } = boss;
  const { x } = heroNear(game, boss.x);

  return STONES_APART.map((aside) => x + aside)
    .filter((spot) => spot === inside(duel, spot, 12))
    .slice(0, STONES);
}

export function playTwin(game, boss, act) {
  strikeDown(game, boss, act, BOTH);
  if (passes(act, TWIN.lands)) {
    const { x, floor } = act;
    releaseWave(game, { x: x - 24, y: floor, direction: -1 });
    releaseWave(game, { x: x + 24, y: floor, direction: 1 });
    throwStones(game, { from: { x, y: floor }, spots: spotsFor(game, boss) });
  }
}
