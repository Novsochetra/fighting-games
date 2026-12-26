import { ENEMY_MOVES } from '../../data/enemies/enemy-moves.js';
import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { across, closePlace, isInOpenPool, middleOf } from './false-naga-places.js';
import { poolOf } from './false-naga-swim.js';

// as its neck winds back it takes its place from the hero so that its teeth, long or short, shut on him,
// but never so far that its coil comes out past the end of the stones that hide it
const ROOM = { left: [34, 92], middle: [100, 148], right: [212, 238] };
// it can still get out of the way of its teeth from here on
const TAKES_AIM = { from: 2, until: 32 };
export const AIMS_AT_MOST = 1.5;
// so near its teeth pass over a hero
const PASSES = 12;

function roomAt(game, x) {
  const place = closePlace(game, x);
  const beside = place < middleOf(game) ? 'left' : 'middle';

  return ROOM[isInOpenPool(game, place) ? 'right' : beside].map((offset) => across(game, offset));
}

const spotFor = (game, { x, facing }, teeth) =>
  clamp(heroNear(game, x).x - facing * teeth, ...roomAt(game, x));

export function aimBite(game, boss, { teeth }, time) {
  const pool = poolOf(boss);
  if (time < TAKES_AIM.from) {
    pool.aim = null;
  }

  if (time >= TAKES_AIM.from && time <= TAKES_AIM.until) {
    pool.aim = spotFor(game, boss, teeth);
  }

  return pool.aim ?? boss.x;
}

// a hero who has come in under its throat as it wound back gets the short one: the two wind back alike
export function takeShorter(game, boss, { teeth, shorter }) {
  const ahead = (heroNear(game, boss.x).x - boss.x) * boss.facing;
  if (ahead < teeth - PASSES) {
    boss.move = ENEMY_MOVES[shorter];
    boss.pool.aim = spotFor(game, boss, boss.move.teeth);
  }
}

export const isAimed = ({ shorter }, time) => Boolean(shorter) && time === TAKES_AIM.until;

export function biteFor(game, boss, bites) {
  const { x } = heroNear(game, boss.x);
  const meets = (id) => {
    const { teeth } = ENEMY_MOVES[id];

    return Math.abs(x - spotFor(game, boss, teeth)) > teeth - PASSES;
  };

  return bites.find(meets) ?? bites[bites.length - 1];
}
