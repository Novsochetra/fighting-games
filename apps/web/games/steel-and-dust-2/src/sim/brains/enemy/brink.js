import { heroNear } from '../../coop/heroes.js';
import { brinkToward, reachOf, wayIn } from '../../fighters/reach.js';
import { keepsToCart } from '../../hazards/cart-crew.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP } from '../../stage/terrain.js';
import { isLandingTaken } from './landing-spot.js';
import { planLeap } from './leap.js';
import { walk } from './movement.js';

// where his feet come down past a brink he goes over, and how much of him may stick out before he steps back
const LANDS = 4;
// so far short of a hero who stands below he comes down
const BEFORE_HIM = 10;
const SLACK = 3;
const STEPS_IN = 0.7;
const PAST = 2;
// stepped back in, he stays for so many ticks, or he would tread to and fro on the edge
const STAYS_IN = 40;

// from the very end of the floor he may still leap further than from where he stands
function canLeapFrom(game, raider, { at }) {
  const lip = {
    ...raider,
    x: raider.x + raider.facing * (at - 1),
    state: 'walk',
    walkDirection: 1,
  };
  const toX = planLeap(game.terrain, lip, heroNear(game, raider.x).x);

  return toX !== null && !isLandingTaken(game, raider, toX);
}

const brinkBefore = ({ terrain }, raider, reach) =>
  brinkToward(terrain, raider, raider.facing, reach.before + 1);

// in his turn to strike he goes down to a hero under him: from up there neither could reach the other
export function comesDown(game, raider) {
  const reach = raider.hasToken && reachOf(missionOf(game), raider);
  const { x, y } = heroNear(game, raider.x);
  if (!reach || y - raider.y <= STEP_UP) {
    return false;
  }

  const brink = brinkBefore(game, raider, reach);
  const isPast = (at) => (x - raider.x) * raider.facing > at + LANDS + BEFORE_HIM;

  return Boolean(brink) && !brink.isFace && !brink.isWater && isPast(brink.at);
}

function goesOver(game, raider, { brink, way }) {
  if (brink.isWater) {
    return canLeapFrom(game, raider, brink);
  }

  return !brink.isFace && (way > brink.at + LANDS || comesDown(game, raider));
}

// on his way to a spot `way` px on he stops where all of him still has floor under it, unless that spot lies past the
// brink and he goes over
export function stopsAtBrink(game, raider, way) {
  const reach = reachOf(missionOf(game), raider);
  const brink = reach && brinkBefore(game, raider, reach);
  const isIn = !raider.hasToken && raider.ai.staysIn > 0;
  const stops = Boolean(brink) && (isIn || !goesOver(game, raider, { brink, way }));
  raider.ai.atBrink = stops ? brink.at : 0;
  if (stops) {
    raider.vx = 0;
  }

  return stops;
}

// one a brink has stopped would still go on, so a leap or a hop is planned for him as for a walker
export function keepWalking(raider) {
  if (raider.ai.atBrink) {
    Object.assign(raider, { state: 'walk', walkDirection: 1 });
  }
}

// how far before a brink he may stand, for one who looks over it, or 0 where he stands as near as he likes
export const looksFrom = (game, raider) =>
  (reachOf(missionOf(game), raider)?.before ?? -PAST) + PAST;

export function backsToBrink(game, raider) {
  const reach = reachOf(missionOf(game), raider);

  return Boolean(reach && brinkToward(game.terrain, raider, -raider.facing, reach.behind + 1));
}

// one who stands with a foot out over a drop or in the face of a step goes on or back until it is
// clear of it
export function stepIn(game, raider) {
  raider.ai.staysIn = Math.max(0, (raider.ai.staysIn ?? 0) - 1);
  if (raider.state !== 'idle' || keepsToCart(game.terrain, raider)) {
    return;
  }

  const ground = { terrain: game.terrain, road: missionOf(game) };
  const way = wayIn(ground, raider, raider.ai.stepsIn ? 0 : SLACK);
  raider.ai.stepsIn = way !== 0;
  if (way !== 0) {
    raider.ai.staysIn = STAYS_IN;
    walk(raider, way, STEPS_IN);
  }
}
