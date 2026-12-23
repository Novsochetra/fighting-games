import { LAKE_COLORS } from '../../art/lake-colors.js';
import { FENCE } from '../../data/lake-hazards.js';
import { randomBetween } from '../../lib/math.js';
import { overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { passesHurdle } from './hurdle-hold.js';
import { passesOver } from './low-fences.js';

const HEIGHT = 40;

export function createFences(fences = []) {
  return fences.map((fence) => ({
    ...fence,
    ...{ hits: 0, cooldown: 0, shake: 0, sides: new Map() },
  }));
}

export const isBroken = (fence) => fence.hits >= FENCE.hits;

export function fenceBox({ x, y }) {
  return { x: x - FENCE.halfWidth, y: y - HEIGHT, width: FENCE.halfWidth * 2, height: HEIGHT };
}

function splinter(game, fence, count) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'chunk',
      x: fence.x + randomBetween(-6, 6),
      y: fence.y - randomBetween(8, 34),
      vx: randomBetween(-2.6, 2.6),
      vy: randomBetween(-3.4, -1),
      life: 50,
      maxLife: 50,
      color: i % 2 ? LAKE_COLORS.stake : LAKE_COLORS.stakeDark,
    });
  }
}

export function strikeFence(game, fence) {
  if (isBroken(fence) || fence.cooldown > 0) {
    return;
  }

  Object.assign(fence, { hits: fence.hits + 1, cooldown: FENCE.cooldown, shake: FENCE.shake });
  const broken = isBroken(fence);
  splinter(game, fence, broken ? 14 : 5);
  shake(game, broken ? 3 : 1, broken ? 10 : 4);
  game.io.sfx(broken ? 'break' : 'blunt', false, { x: fence.x });
}

export function fencesIn(game, area) {
  return game.fences.filter((fence) => !isBroken(fence) && overlaps(area, fenceBox(fence)));
}

// a fighter stays on the side of the stakes it was on, in the air or not, until they are broken;
// one set down well past them (a respawn, an ultimate, a partner rejoining) takes its new side
function holdBack(fence, fighter) {
  const sideNow = Math.sign(fighter.x - fence.x) || -1;
  const heldSide = fence.sides.get(fighter) ?? sideNow;
  const side = Math.abs(fighter.x - fence.x) > FENCE.reach ? sideNow : heldSide;
  const limit = fence.x + side * FENCE.halfWidth;

  if (side < 0 ? fighter.x > limit : fighter.x < limit) {
    fighter.x = limit;
    fighter.vx = 0;
  }

  fence.sides.set(fighter, side);
}

const vaultsOver = ({ airborne, move }) => airborne && Boolean(move?.vaults);

// as a screen locks past a fence a hero is brought along over it, and it holds him back no more: out of
// sight, it would pin him at the screen's edge
const isLeftBehind = ({ arena }, { x }, { side }) =>
  side === 'player' && Boolean(arena) && x < arena.left;

// whoever a fence lets by, a raider on his pole among them, is held to the side he comes down on
function goesBy(game, fence, fighter) {
  const isBy =
    isLeftBehind(game, fence, fighter) ||
    vaultsOver(fighter) ||
    passesOver(fence, fighter) ||
    passesHurdle(game, fence, fighter);
  if (isBy) {
    fence.sides.delete(fighter);
  }

  return isBy;
}

export function updateFences(game) {
  for (const fence of game.fences) {
    fence.cooldown = Math.max(0, fence.cooldown - 1);
    fence.shake = Math.max(0, fence.shake - 1);
    for (const fighter of isBroken(fence) ? [] : game.fighters) {
      if (fighter.state !== 'ult' && !goesBy(game, fence, fighter)) {
        holdBack(fence, fighter);
      }
    }
  }
}
