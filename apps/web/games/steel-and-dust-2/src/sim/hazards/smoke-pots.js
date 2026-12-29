import { EMBER_FLASH } from '../../art/smoke-colors.js';
import { SMOKE_CARRIER_TUNING as TUNING } from '../../data/smoke-carrier.js';
import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { bodyPoint } from '../fighters/body-point.js';
import { floorUnder } from '../fighters/terrain-motion.js';
import { addSparks } from '../fx/particles.js';
import { addFanPuffs, addPotBreak, addSmokePuff } from '../fx/smoke-puffs.js';
import { floorBelow } from '../stage/terrain.js';
import { leaveSmoke } from './smoke-clouds.js';

// a clay pot of leaves hurts no one
export const SMOKE_RULES = {
  smokePot: {
    range: 200,
    area: (shot) => ({ x: shot.x - 3, y: shot.y - 3, width: 6, height: 6 }),
    hit: null,
    enemyWeapon: 'none',
  },
};

// how far a stroke of the fan bends the top of a cloud
const LEAN = 8;

const ticksToFall = (drop) =>
  (-TUNING.lift + Math.sqrt(TUNING.lift ** 2 + 2 * TUNING.gravity * Math.max(0, drop))) /
  TUNING.gravity;

export function throwSmokePot(game, thrower) {
  const { x, y } = bodyPoint(thrower, TUNING.release);
  const hero = heroNear(game, thrower.x);
  const reach = (hero.x - x) * thrower.facing - TUNING.short;
  const speed = clamp(reach / ticksToFall(floorUnder(game.terrain, hero) - y), 0.3, 3.4);

  game.projectiles.push({
    kind: 'smokePot',
    owner: thrower,
    x,
    y,
    vy: TUNING.lift,
    direction: thrower.facing,
    side: thrower.side,
    time: 0,
    damage: 0,
    speed,
    hitTargets: new Set(),
  });
  game.io.sfx('swingSpear', false, { vol: 0.5, x: thrower.x, dir: thrower.facing });
}

function breakPot(game, pot, floor) {
  pot.dead = true;
  leaveSmoke(game, { x: pot.x, y: floor });
  game.smokeClouds[game.smokeClouds.length - 1].owner = pot.owner;
  addSparks(game, { x: pot.x, y: floor - 4, count: 8, color: EMBER_FLASH.flame, speed: 2.2 });
  addPotBreak(game, { x: pot.x, y: floor });
}

export function flySmokePot(game, pot) {
  const floor = floorBelow(game.terrain, pot.x, pot.y);
  pot.y += pot.vy;
  pot.vy += TUNING.gravity;
  if (pot.time % 4 === 0) {
    addSmokePuff(game, { x: pot.x - pot.direction * 6, y: pot.y - 2, size: 1, life: 20 });
  }

  if (pot.y >= floor - 2) {
    breakPot(game, pot, floor);
  }
}

export const cloudsOf = (game, carrier) =>
  game.smokeClouds.filter((cloud) => cloud.owner === carrier);

export const smokeOut = (game, carrier) =>
  cloudsOf(game, carrier).length +
  game.projectiles.filter((shot) => shot.kind === 'smokePot' && shot.owner === carrier).length;

// each tick of the sweep moves every cloud ahead of him a little on
export function creepSmoke(game, carrier, move) {
  for (const cloud of cloudsOf(game, carrier)) {
    if ((cloud.x - carrier.x) * carrier.facing > 0) {
      cloud.fanned = true;
      cloud.x += (carrier.facing * TUNING.creep) / move.active;
      cloud.lean = move.strokes.includes(carrier.moveTime) ? carrier.facing * LEAN : cloud.lean;
    }
  }

  if (move.strokes.includes(carrier.moveTime)) {
    addFanPuffs(game, { x: carrier.x + carrier.facing * 22, y: carrier.y, facing: carrier.facing });
  }
}
