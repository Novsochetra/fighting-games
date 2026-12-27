import { toppleSpan } from '../../../../src/data/topples.js';
import { shoreToStrike, toppleComing } from './shores.js';
import { HIGH_ABOVE, idle, strikesNow, walkOn, wallAhead } from './walking.js';

// how near a shore he strikes it from, and how far past its ends he stands clear of a falling one
const SHORE_REACH = 20;
const CLEAR = 14;
// a shore he cannot get at in this long is left up, and he goes on without the bridge
const GIVE_UP_AFTER = 420;

function keepClear(game, topple) {
  const { from, to } = toppleSpan(topple);
  const { x } = game.player;
  const intent = idle();
  if (x > from - CLEAR && x < to + CLEAR) {
    intent.move = x < (from + to) / 2 ? -1 : 1;
    intent.jump = wallAhead(game);
  }

  return intent;
}

function fellShore(game, memory, shore) {
  const hero = game.player;
  const gap = shore.x - hero.x;
  if (Math.abs(gap) > SHORE_REACH) {
    return walkOn(game, memory, Math.sign(gap));
  }

  const intent = idle();
  intent.move = gap && Math.sign(gap) !== hero.facing ? Math.sign(gap) : 0;
  intent.light = strikesNow(game);
  intent.jump = hero.y - shore.y > HIGH_ABOVE;

  return intent;
}

export function steerBridge(game, memory) {
  const coming = toppleComing(game);
  if (coming) {
    return keepClear(game, coming);
  }

  const shore = shoreToStrike(game, memory.leftUp);
  if (shore && memory.still > GIVE_UP_AFTER) {
    memory.leftUp.add(shore);
    memory.still = 0;
  }

  return shore && fellShore(game, memory, shore);
}
