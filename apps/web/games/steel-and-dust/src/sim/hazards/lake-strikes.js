import { overlaps } from '../combat/boxes.js';
import { breakablesIn, strikeBreakable } from './breakables.js';
import { fencesIn, strikeFence } from './fences.js';
import { batBomb, bombBox } from './gyro-bombs.js';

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

export function strikeLakeProps(game, area, { direction, struck }) {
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

  for (const bomb of game.lakeRaid?.bombs ?? []) {
    if (!bomb.batted && overlaps(area, bombBox(bomb))) {
      batBomb(game, bomb, direction);
    }
  }
}
