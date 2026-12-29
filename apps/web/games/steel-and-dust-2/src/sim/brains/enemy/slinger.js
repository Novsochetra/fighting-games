import { startMove } from '../../fighters/actions.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { stopsAtBrink } from './brink.js';
import { keepLine } from './line.js';
import { standStill, walk } from './movement.js';
import { isBackedUp } from './in-his-way.js';
import { thinkPerch } from './perch.js';
import { waitsForShot } from './shut-end.js';
import { countBlow, countToThrow } from './turns.js';
import { heroNear } from '../../coop/heroes.js';
import { hasFollowedFar } from '../../stage/left-behind.js';
import { currentZone, missionOf } from '../../stage/mission.js';

const DEFAULT_KEEP_AWAY = [64, 125];
// how far over or under a hero he still throws; one who throws off wall tops (`throwsDown`, his
// type's or his zone's) reaches further down
const LEVELS = 50;
export const NEAREST_THROW = 30;

const under = (game, slinger) => heroNear(game, slinger.x).y - slinger.y;

function isTooFarUnder(game, slinger) {
  const down = slinger.def.throwsDown ?? currentZone(game)?.throwsDown ?? LEVELS;

  return under(game, slinger) >= down;
}

export const inLine = (game, slinger) =>
  under(game, slinger) > -LEVELS && !isTooFarUnder(game, slinger);

// with his turn come and the hero too far under him he goes down to him, on a road whose raiders end a lull (`lullEnds`
// on its mission), or both would stand there for good
const goesDown = (game, slinger) =>
  Boolean(missionOf(game).lullEnds) &&
  slinger.hasToken &&
  slinger.ai.cooldown <= 0 &&
  isTooFarUnder(game, slinger);

function canThrow(game, slinger, { distance, playerDown }) {
  return (
    countToThrow(game, slinger) &&
    !playerDown &&
    distance > NEAREST_THROW &&
    distance < slinger.def.range + 40 &&
    inLine(game, slinger) &&
    !waitsForShot(game, slinger)
  );
}

const mayFollow = (game, slinger, way) =>
  !hasFollowedFar(game, slinger) && !stopsAtBrink(game, slinger, way);

export function keepDistance(game, slinger, distance, [near, far]) {
  const bounds = arenaBounds(game, slinger);
  const cornered = slinger.x <= bounds.min + 2 || slinger.x >= bounds.max - 2;
  if (distance < near && !cornered && !isBackedUp(game, slinger)) {
    walk(slinger, -1, 1);
  } else if (distance > far && mayFollow(game, slinger, distance - far)) {
    walk(slinger, 1, 1);
  } else {
    standStill(slinger);
  }
}

// holds the middle distance and throws knives, fire pots, bolts or sand, from a platform when
// there is one near
export function thinkSlinger(game, slinger, situation) {
  const keepAway = slinger.def.keepAway || DEFAULT_KEEP_AWAY;
  if (goesDown(game, slinger) && !stopsAtBrink(game, slinger, situation.distance)) {
    walk(slinger, 1, 1);
    return;
  }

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
