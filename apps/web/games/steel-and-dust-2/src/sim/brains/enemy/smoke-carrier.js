import { SMOKE_CARRIER_TUNING as TUNING } from '../../../data/smoke-carrier.js';
import { randomBetween } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { releaseToken } from '../../fighters/tokens.js';
import { cloudsOf, smokeOut } from '../../hazards/smoke-pots.js';
import { keepDistance } from './slinger.js';

const onScreen = (game, fighter) => {
  const { left, right } = screenEdges(game);

  return fighter.x > left + 16 && fighter.x < right - 16;
};

const hovers = (raider) =>
  raider.side === 'enemy' &&
  raider.state !== 'ko' &&
  !raider.hasToken &&
  !raider.def.boss &&
  !raider.def.ranged;

// raiders waiting their turn like to wait in his smoke
function drawRaidersIn(game, carrier, hero) {
  const [near, far] = TUNING.hide;
  for (const cloud of cloudsOf(game, carrier)) {
    const gap = Math.abs(cloud.x - hero.x);
    if (gap < near || gap > far) {
      continue;
    }

    const side = Math.sign(cloud.x - hero.x);
    for (const raider of game.fighters.filter(hovers)) {
      if (Math.sign(raider.x - hero.x) === side) {
        raider.ai.spacing = gap;
      }
    }
  }
}

function tryShove(game, carrier, { distance, playerDown }) {
  const hero = heroNear(game, carrier.x);
  const close = distance <= TUNING.shoveReach && !playerDown && !hero.airborne;

  return close && onOneLevel(game.terrain, carrier, hero) && startMove(game, carrier, 'smokeShove');
}

function tryLob(game, carrier, { distance, playerDown }) {
  carrier.ai.potAt ??= game.tickCount;

  const inReach = distance >= TUNING.throwFrom && distance <= TUNING.throwTo;
  const level = Math.abs(heroNear(game, carrier.x).y - carrier.y) < 50;
  if (playerDown || !inReach || !level || game.tickCount < carrier.ai.potAt) {
    return false;
  }

  if (!onScreen(game, carrier) || smokeOut(game, carrier) >= TUNING.mostClouds) {
    return false;
  }

  carrier.ai.potAt = game.tickCount + Math.round(randomBetween(...TUNING.potWait));

  return startMove(game, carrier, 'smokeLob');
}

function tryFan(game, carrier) {
  const hero = heroNear(game, carrier.x);
  const ready = cloudsOf(game, carrier).some(
    (cloud) =>
      !cloud.fanned &&
      cloud.time >= TUNING.fanAfter &&
      (cloud.x - carrier.x) * carrier.facing > 0 &&
      (hero.x - cloud.x) * carrier.facing > TUNING.creep,
  );

  return ready && startMove(game, carrier, 'smokeFan');
}

// he hurts too little to hold an attack token: it goes back for a raider who can use it
export function thinkSmokeCarrier(game, carrier, situation) {
  releaseToken(game, carrier);
  drawRaidersIn(game, carrier, heroNear(game, carrier.x));

  const rested = carrier.ai.cooldown <= 0;
  if (
    rested &&
    (tryShove(game, carrier, situation) ||
      tryFan(game, carrier) ||
      tryLob(game, carrier, situation))
  ) {
    return;
  }

  keepDistance(game, carrier, situation.distance, TUNING.keepAway);
}
