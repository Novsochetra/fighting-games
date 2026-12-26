import { heroesOf } from '../../sim/coop/heroes.js';

// how near another hero stands for the two to be one dark shape
const BESIDE = { across: 12, high: 24 };
// how far a boss in the pools reaches astern and ahead of it, and ahead while its neck lies `atRest`
const BODY = { astern: 34, ahead: 26, atRest: 62 };
// deeper than this it is under the water
const SUNK = 40;

const isBeside = (hero, other) =>
  Math.abs(other.x - hero.x) < BESIDE.across && Math.abs(other.y - hero.y) < BESIDE.high;

function isBeforeBody(hero, { x, facing, pool }) {
  if (!pool || pool.sunk > SUNK) {
    return false;
  }

  const ahead = (hero.x - x) * facing;

  return ahead > -BODY.astern && ahead < (pool.lean ? BODY.atRest : BODY.ahead);
}

// a hero in the dark clothes of the road is lost before a dark body: another hero's, or a snake's as
// big as a house
export function isLostInCrowd(game, hero) {
  const others = heroesOf(game).filter((other) => other !== hero);

  return (
    others.some((other) => isBeside(hero, other)) ||
    game.fighters.some((fighter) => isBeforeBody(hero, fighter))
  );
}
