import { heroNear } from '../../coop/heroes.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { gapOfFriends } from '../../fighters/separate.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, floorBelow } from '../../stage/terrain.js';
import { looksFrom } from './brink.js';
import { HOP_REACH, isResting } from './hop.js';
import { landingSpot } from './landing-spot.js';
import { standStill } from './movement.js';

const othersOf = (game, raider) =>
  game.fighters.filter(
    (one) => one !== raider && one.side === 'enemy' && one.state !== 'ko' && !one.posted,
  );

const isLineAhead = (game, raider, road) =>
  othersOf(game, raider).some((one) => {
    const ahead = (one.x - raider.x) * raider.facing;

    return (
      one.ai.inLine &&
      ahead > 0 &&
      ahead < gapOfFriends(one, raider, road) &&
      onOneLevel(game.terrain, one, raider)
    );
  });

// half of one who stands there would show at the screen's edge
const HALF = 10;

const isInSight = (game, { x }) => {
  const { left, right } = screenEdges(game);

  return x > left - HALF && x < right + HALF;
};

// one still on his way in stays out of sight while another is close before him, on a road whose raiders keep apart
export function waitsOutside(game, raider) {
  const road = missionOf(game);
  if (!road.raidersApart || isInSight(game, raider)) {
    return false;
  }

  return othersOf(game, raider).some((one) => {
    const ahead = (one.x - raider.x) * raider.facing;

    return (
      !one.def.boss &&
      !one.airborne &&
      ahead > 0 &&
      ahead < gapOfFriends(one, raider, road) &&
      Math.abs(one.y - raider.y) <= HOP_REACH
    );
  });
}

// how far before the edge of a step he stops
const LIP = 10;

// off the edge of a step he would come down on whoever stands close under it: there is room for him once that one
// has gone, or it is his own turn to strike
function comesDownOn(game, raider, road) {
  const { terrain } = game;
  const ahead = raider.x + raider.facing * Math.max(LIP, looksFrom(game, raider));
  const floor = floorBelow(terrain, ahead, raider.y);
  if (raider.hasToken || floor - raider.y <= STEP_UP) {
    return false;
  }

  return othersOf(game, raider).some(
    (one) =>
      Math.abs(one.y - floor) <= STEP_UP &&
      Math.abs(one.x - ahead) < gapOfFriends(one, raider, road),
  );
}

// he who stands in line still means to go on, so his next step is planned as a walker's
const asWalker = (raider) => ({ ...raider, state: 'walk', walkDirection: 1 });

function mustWait(game, raider, { plan, road }) {
  const goesUp = plan?.action === 'hop';
  if (goesUp && (isResting(raider) || landingSpot(game, raider, plan) === null)) {
    return true;
  }

  return (
    raider.state === 'walk' &&
    raider.walkDirection > 0 &&
    (isLineAhead(game, raider, road) || comesDownOn(game, raider, road))
  );
}

// on a road whose raiders keep apart (`raidersApart` on its mission) they go up a step, or down one, one by one: the
// next stands before it, and whoever comes after stands behind him, or all of them would hop onto one spot
export function standsInLine(game, raider, planClimb) {
  const road = missionOf(game);
  if (!road.raidersApart) {
    return false;
  }

  const walker = raider.ai.inLine ? asWalker(raider) : raider;
  const plan = planClimb(game.terrain, walker, heroNear(game, raider.x), road);
  raider.ai.inLine = mustWait(game, walker, { plan, road });
  raider.ai.waited = raider.ai.inLine ? (raider.ai.waited ?? 0) + 1 : 0;
  if (raider.ai.inLine) {
    standStill(raider);
  } else if (walker !== raider) {
    // his turn, or he has waited long enough: standing, he would plan no hop and take his place in the line again
    Object.assign(raider, { state: 'walk', walkDirection: 1 });
  }

  return raider.ai.inLine;
}
