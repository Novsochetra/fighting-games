import { clamp } from '../../../lib/math.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { releaseToken } from '../../fighters/tokens.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, faceAhead, groundAt } from '../../stage/terrain.js';
import { ledgeBehind } from './climb.js';
import { HOP_REACH, hop, isResting } from './hop.js';
import { lineOf } from './line-order.js';
import { walk } from './movement.js';
import { heroNear } from '../../coop/heroes.js';

// he goes this much further off than asked, so that he does not come and go over one spot
const SPARE = 14;
const GIVES_UP = 70;
const SETTLED = 60;
const SPACING = [40, 104];
// where a hop onto the tread behind him comes down
const LAND_IN = 10;

// a board stands out before the one who carries it
function crowds(terrain, raider, other, { apart, boardApart }) {
  const least = raider.def.woodBoard || other.def.woodBoard ? boardApart : apart;

  return (
    other.side === raider.side &&
    other.state !== 'ko' &&
    !other.entering &&
    !other.airborne &&
    Math.abs(other.x - raider.x) < least &&
    onOneLevel(terrain, other, raider)
  );
}

// whoever came first keeps his place
const twinOf = ({ fighters, terrain }, raider, room) =>
  fighters.slice(0, fighters.indexOf(raider)).find((other) => crowds(terrain, raider, other, room));

// away from the other, but back from the hero where they stand in one spot
function placeFor(game, raider, { twin, apart }) {
  const side = Math.sign(raider.x - twin.x) || -raider.facing;
  const { min, max } = arenaBounds(game, raider);
  const x = twin.x + side * (apart + SPARE);

  return x > min && x < max ? { x, ticks: GIVES_UP } : null;
}

// with a tread in his way there is room for him up on it
function hopUp(game, raider, side) {
  const { terrain } = game;
  const faceX = faceAhead(terrain, raider, side, STEP_UP);
  const toX = faceX + side * LAND_IN;
  const rise = raider.y - groundAt(terrain, toX);

  if (rise <= HOP_REACH && !isResting(raider)) {
    hop(game, raider, { toX, faceX, rise });
  }
}

function stayHere(game, { ai, x }, isThere) {
  ai.spacing = clamp(Math.abs(heroNear(game, x).x - x), ...SPACING);
  Object.assign(ai, { place: null, settled: isThere ? 0 : SETTLED });
}

function walkOff(game, raider) {
  const { place } = raider.ai;
  place.ticks--;

  const gap = place.x - raider.x;
  const side = Math.sign(gap);
  const isBarred = faceAhead(game.terrain, raider, side, STEP_UP) !== null;
  if (isBarred) {
    hopUp(game, raider, side);
  }

  const isThere = Math.abs(gap) < 2;
  const isBack = side !== raider.facing;
  const isStuck = isBarred || place.ticks <= 0 || (isBack && ledgeBehind(game.terrain, raider));
  if (isThere || isStuck) {
    stayHere(game, raider, isThere);

    return raider.airborne;
  }

  walk(raider, isBack ? -1 : 1, 0.8);

  return true;
}

// he could not get away just now: he fights on where he is for a while before he looks again
function coolOff({ ai }) {
  ai.settled = Math.max(0, (ai.settled ?? 0) - 1);

  return ai.settled > 0;
}

// on a road that asks (`crew.apart`), where they do not wait in a line (line.js), the later of two in
// one spot steps away from the other, and lets somebody else have his turn to strike: true while he does
export function stepOffTwin(game, raider) {
  const { crew } = missionOf(game);
  if (!crew?.apart || lineOf(game) || coolOff(raider)) {
    return false;
  }

  if (!raider.ai.place) {
    const twin = twinOf(game, raider, crew);
    raider.ai.place = twin ? placeFor(game, raider, { twin, apart: crew.apart }) : null;
    if (!raider.ai.place) {
      return false;
    }

    releaseToken(game, raider);
  }

  return walkOff(game, raider);
}
