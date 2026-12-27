import { BOAT_KINDS } from '../../data/boats.js';
import { overlaps } from '../combat/boxes.js';
import { breakablesIn, strikeBreakable } from './breakables.js';
import { fencesIn, strikeFence } from './fences.js';
import { knockProp, timberPropsIn } from './timber-props.js';
import { batBomb, bombBox } from './gyro-bombs.js';
import { gyroBox, strikeGyro } from './gyro-down.js';
import { hitRaiderBoat, hullBox } from './boat-wreck.js';

// a swing counts once on each thing it reaches, however many ticks it is out; a shot or a
// shockwave has no swing to remember, so the things it strikes keep a short cooldown instead
function firstTouch(struck, thing) {
  if (!struck) {
    return true;
  }

  const first = !struck.has(thing);
  struck.add(thing);

  return first;
}

function strikeProps(game, area, struck) {
  for (const thing of breakablesIn(game, area)) {
    if (firstTouch(struck, thing)) {
      strikeBreakable(game, thing);
    }
  }

  for (const fence of fencesIn(game, area)) {
    if (firstTouch(struck, fence)) {
      strikeFence(game, fence);
    }
  }

  for (const prop of timberPropsIn(game, area)) {
    if (firstTouch(struck, prop)) {
      knockProp(game, prop);
    }
  }
}

// no blow finds a cart, or the oxen that draw it
function strikeBoats(game, area, struck) {
  for (const boat of (game.boats ?? []).filter(
    ({ raiders, kind }) => raiders && !BOAT_KINDS[kind].cart,
  )) {
    if (overlaps(area, hullBox(boat)) && firstTouch(struck, boat)) {
      hitRaiderBoat(game, boat);
    }
  }
}

function strikeRaid(game, area, { direction, struck }) {
  const { gyro, bombs } = game.lakeRaid;
  if (gyro && overlaps(area, gyroBox(gyro)) && firstTouch(struck, gyro)) {
    strikeGyro(game, gyro);
  }

  for (const bomb of bombs) {
    if (!bomb.batted && overlaps(area, bombBox(bomb))) {
      batBomb(game, bomb, direction);
    }
  }
}

export function strikeLakeProps(game, area, { direction, struck }) {
  strikeProps(game, area, struck);
  strikeBoats(game, area, struck);
  if (game.lakeRaid) {
    strikeRaid(game, area, { direction, struck });
  }
}
