import { BAT_STREAM } from '../../data/bat-stream.js';
import { STEP_UP, floorBelow, isWall, waterAt } from '../stage/terrain.js';
import { streamShares, streamSpec } from './bat-stream.js';
import { inFirelight } from './fires.js';

// one in the air, just hauled out of the water, still walking in or braced for what he is doing rides
// it out, and no boss is moved by it
const steady = (game, fighter) =>
  fighter.airborne ||
  fighter.entering ||
  fighter.invincible > 0 ||
  fighter.state === 'ko' ||
  fighter.state === 'ult' ||
  (fighter.state === 'attack' && fighter.move.braced) ||
  fighter === game.boss;

const inTheLee = (spec, x) => spec.lee.some(([from, to]) => x >= from && x <= to);

export const isInStream = (game, fighter) =>
  !steady(game, fighter) && !inTheLee(streamSpec(game), fighter.x) && !inFirelight(game, fighter);

// the stream walks no one off an edge or into water he cannot see in its dark: he is held at the
// brink, and stops at the face of a rise as one walking does
function holdsAt(terrain, fighter, toX) {
  if (isWall(terrain, toX, fighter.y)) {
    return true;
  }

  const floor = floorBelow(terrain, toX, fighter.y);

  return floor - fighter.y > STEP_UP || (waterAt(terrain, toX) !== null && floor > fighter.y);
}

function paceOf(fighter, push) {
  const walk = fighter.def?.speed;

  return walk ? Math.min(push, walk * BAT_STREAM.raiderShare) : push;
}

export function pushWithStream(game) {
  const spec = streamSpec(game);
  const { push } = streamShares(game);
  if (!spec || spec.sky || push === 0) {
    return;
  }

  for (const fighter of game.fighters) {
    if (!isInStream(game, fighter)) {
      continue;
    }

    const toX = fighter.x - paceOf(fighter, spec.push * push);
    if (!holdsAt(game.terrain, fighter, toX)) {
      fighter.x = toX;
    }
  }
}
