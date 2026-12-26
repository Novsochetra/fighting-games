import { clamp } from '../../../lib/math.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { missionOf } from '../../stage/mission.js';
import { floorBelow, groundAt, platformUnder } from '../../stage/terrain.js';
import { drop, hop, isResting, isWet, lipAhead } from './hop.js';
import { walk } from './movement.js';
import { heroNear } from '../../coop/heroes.js';

// a leap off a ledge comes down this far past its lip, from no further back than `FAR`; off a tread no
// higher than `TREAD` he only steps down
const CLEAR_OF_LIP = 12;
const FAR = 30;
const TREAD = 40;

function leapOffLedge(game, raider, { side, reach }) {
  const { terrain } = game;
  const lip = lipAhead(terrain, raider, side, reach);
  const toX = lip + side * CLEAR_OF_LIP;
  const { min, max } = arenaBounds(game, raider);
  if (lip === null || toX < min || toX > max || isWet(terrain, toX)) {
    return false;
  }

  const height = groundAt(terrain, toX) - raider.y;
  if (height <= TREAD || Math.abs(toX - raider.x) > FAR) {
    walk(raider, side * raider.facing, 1);
  } else {
    hop(game, raider, { toX, faceX: null, rise: 0 });
  }

  return true;
}

// the ticks he has stood over a hero who is near and far below, even one who leaps up at him; they run
// back as fast when he is not. One with no room up there to back off waits for less
function countWait(game, raider, { hero, below, after, hemmed, reach }) {
  const footing = hero.airborne ? floorBelow(game.terrain, hero.x, hero.y) : hero.y;
  const isOver = footing - raider.y > below && Math.abs(hero.x - raider.x) < reach;
  raider.ai.over = clamp((raider.ai.over ?? 0) + (isOver ? 1 : -1), 0, after);

  return raider.ai.over >= (raider.ai.barred > 0 ? hemmed : after);
}

// on a road that asks (`crew.comesDown`) nobody waits on a ledge for a hero under it to come up: true
// once he is on his way down
export function tryComeDown(game, raider) {
  const rule = missionOf(game).crew?.comesDown;
  if (!rule) {
    return false;
  }

  const hero = heroNear(game, raider.x);
  const reach = raider.def.ranged ? rule.inRange : rule.beside;
  if (!countWait(game, raider, { ...rule, hero, reach }) || isResting(raider)) {
    return false;
  }

  if (platformUnder(game.terrain, raider.x, raider.y)) {
    return drop(game, raider);
  }

  const side = Math.sign(hero.x - raider.x) || raider.facing;

  return leapOffLedge(game, raider, { side, reach });
}
