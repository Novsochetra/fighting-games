import { startMove } from '../../fighters/actions.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { currentZone } from '../../stage/mission.js';
import { keepLine } from './line.js';
import { standStill, walk } from './movement.js';
import { thinkPerch } from './perch.js';
import { countBlow, countToThrow } from './turns.js';
import { heroNear } from '../../coop/heroes.js';

const DEFAULT_KEEP_AWAY = [64, 125];
// how far over or under a hero he still throws; one who throws off wall tops (`throwsDown`, his
// type's or his zone's) reaches further down
const LEVELS = 50;
export const NEAREST_THROW = 30;

export function inLine(game, slinger) {
  const under = heroNear(game, slinger.x).y - slinger.y;
  const down = slinger.def.throwsDown ?? currentZone(game)?.throwsDown ?? LEVELS;

  return under > -LEVELS && under < down;
}

function canThrow(game, slinger, { distance, playerDown }) {
  return (
    countToThrow(game, slinger) &&
    !playerDown &&
    distance > NEAREST_THROW &&
    distance < slinger.def.range + 40 &&
    inLine(game, slinger)
  );
}

function keepDistance(game, slinger, distance, [near, far]) {
  const bounds = arenaBounds(game, slinger);
  const cornered = slinger.x <= bounds.min + 2 || slinger.x >= bounds.max - 2;
  if (distance < near && !cornered) {
    walk(slinger, -1, 1);
  } else if (distance > far) {
    walk(slinger, 1, 1);
  } else {
    standStill(slinger);
  }
}

// holds the middle distance and throws knives, fire pots, bolts or sand, from a platform when
// there is one near
export function thinkSlinger(game, slinger, situation) {
  const keepAway = slinger.def.keepAway || DEFAULT_KEEP_AWAY;
  const perch = thinkPerch(game, slinger, situation.distance, keepAway);
  if (perch === 'moving') {
    return;
  }

  if (canThrow(game, slinger, situation)) {
    startMove(game, slinger, slinger.def.rangedMove || 'toss');
    countBlow(game, slinger);
  } else if (perch === 'perched') {
    standStill(slinger);
  } else if (!keepLine(game, slinger, situation.distance)) {
    keepDistance(game, slinger, situation.distance, keepAway);
  }
}
