import { randomBetween } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { GRAVITY } from '../../fighters/physics.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { airBoatUnder } from '../../hazards/air-boats.js';
import { STEP_UP, floorBelow } from '../../stage/terrain.js';
import { HOP_REACH } from './hop.js';

// a hero this close he does not stand for long, and now and then he is off as soon as he has jabbed:
// how near, and the chance a tick
const CROWDED = [30, 0.09];
const HAS_STRUCK = [56, 0.03];
// he comes in from further than he jabs, now and then
const VAULT_IN = { from: 54, to: 128, chance: 0.06 };
// ticks from one vault to the next of his own choosing: he is soon off again from beside a hero
const REST = { poleHop: 150, vaultIn: 115 };
// between his blows he keeps further off than others do, a vault away
const SPACING = { from: 74, to: 112 };
// how far past a hero he comes down, or back from one with no room there
const PAST = 64;
const BACK = 74;
const DOWN = 24;
// never so near an edge that he slides off it as he lands
const LIP = 12;

// a gap is a drop this deep, begun this near his feet; its far bank is within a pole's reach, and has
// room to come down on past its lip
const GAP = { deep: 24, look: 14, widest: 108, step: 2, landIn: 14, room: 28 };
// pressed by a hero he runs for a breach from further back, but no vault carries him past this
const LOOK_BACK = 40;
const LONGEST = 130;
// the screen may scroll on while he is in the air, and its edge would push him down in the gap
const EDGE_ROOM = 18;

const hasFooting = (terrain, x, y) => floorBelow(terrain, x, y - HOP_REACH) - y <= STEP_UP;

// a bank, not the top of a broken column, nor two of them a stride apart
function isBank(terrain, { x, y }, side) {
  for (let along = 0; along <= GAP.room; along += GAP.step * 2) {
    if (!hasFooting(terrain, x + side * along, y)) {
      return false;
    }
  }

  return true;
}

function lipAhead(terrain, { x, y }, { side, look }) {
  for (let step = GAP.step; step <= look; step += GAP.step) {
    if (floorBelow(terrain, x + side * step, y) - y >= GAP.deep) {
      return step;
    }
  }

  return null;
}

export function farBank(terrain, { x, y }, side, look = GAP.look) {
  const lip = lipAhead(terrain, { x, y }, { side, look });
  if (lip === null) {
    return null;
  }

  for (let step = lip; step <= lip + GAP.widest; step += GAP.step) {
    const bank = x + side * step;
    if (isBank(terrain, { x: bank, y }, side)) {
      return bank + side * GAP.landIn;
    }
  }

  return null;
}

// up on the pole at the move's `vaultAt`, thrown to be down on the spot as its `active` runs out
export function vaultOff(_game, raider, move) {
  const { x, y } = raider.ai.vaultTo;
  Object.assign(raider, {
    vx: (x - raider.x) / move.active,
    vy: (y - raider.y) / move.active - (GRAVITY * (move.active + 1)) / 2,
    airborne: true,
  });
}

function takeOff(game, raider, id) {
  raider.ai.vaultReadyAt = game.tickCount + REST[id];

  return startMove(game, raider, id);
}

function vaultTo(game, raider, x) {
  raider.ai.vaultTo = { x, y: floorBelow(game.terrain, x, raider.y - HOP_REACH) };
  raider.facing = x >= raider.x ? 1 : -1;

  return takeOff(game, raider, 'poleHop');
}

// off a boat that takes him along in the air he comes down on it again, never on what stands still
function leavesHisBoat(game, raider, x) {
  const boat = airBoatUnder(game, raider);

  return boat !== null && (x < boat.x || x > boat.x + boat.width);
}

function canLandAt(game, raider, x) {
  const { min, max } = arenaBounds(game, raider);
  const isNear = x >= min + EDGE_ROOM && x <= max - EDGE_ROOM && Math.abs(x - raider.x) <= LONGEST;

  const hasFloor = (spot) => floorBelow(game.terrain, spot, raider.y - HOP_REACH) - raider.y < DOWN;

  return (
    isNear &&
    !leavesHisBoat(game, raider, x) &&
    hasFloor(x - LIP) &&
    hasFloor(x) &&
    hasFloor(x + LIP)
  );
}

function wayOut(game, raider, hero) {
  const side = Math.sign(hero.x - raider.x) || raider.facing;
  const spots = [
    farBank(game.terrain, raider, -side, LOOK_BACK),
    hero.x + side * PAST,
    raider.x - side * BACK,
  ];

  return spots.find((x) => x !== null && canLandAt(game, raider, x));
}

// a raider walking at `targetX` with a gap in the way, a breach or a fallen span, vaults it when that
// is on the far bank, and stops at the lip when it is not
export function vaultAcross(game, raider, targetX) {
  if (raider.state !== 'walk' || raider.walkDirection <= 0) {
    return false;
  }

  const side = raider.facing;
  const x = farBank(game.terrain, raider, side);
  const isPast = x !== null && side * (targetX - x) > -GAP.landIn;

  return isPast && canLandAt(game, raider, x) && vaultTo(game, raider, x);
}

function wantsOut({ ai }, distance) {
  const [near] = CROWDED;
  const [reach, chance] = distance < near || ai.cooldown <= 0 ? CROWDED : HAS_STRUCK;

  return distance < reach && Math.random() < chance;
}

function comesIn(raider, { distance, playerDown }) {
  const { from, to, chance } = VAULT_IN;

  return (
    raider.hasToken &&
    raider.ai.cooldown <= 0 &&
    !playerDown &&
    distance > from &&
    distance < to &&
    Math.random() < chance
  );
}

// he strikes from the end of his pole, is gone over the head of whoever comes too close, and drops
// back in on him from afar
export function tryVault(game, raider, situation) {
  if (raider.ai.spacing < SPACING.from) {
    raider.ai.spacing = randomBetween(SPACING.from, SPACING.to);
  }

  const hero = heroNear(game, raider.x);
  const isResting = game.tickCount < (raider.ai.vaultReadyAt ?? 0);
  if (isResting || !onOneLevel(game.terrain, raider, hero)) {
    return false;
  }

  if (wantsOut(raider, situation.distance)) {
    const x = wayOut(game, raider, hero);
    return x !== undefined && vaultTo(game, raider, x);
  }

  return comesIn(raider, situation) && takeOff(game, raider, 'vaultIn');
}
