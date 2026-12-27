import { LAKE_COLORS } from '../../art/lake-colors.js';
import { FENCE } from '../../data/lake-hazards.js';
import { randomBetween } from '../../lib/math.js';
import { overlaps } from '../combat/boxes.js';
import { heroNear } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { breaksInPieces, throwPieces } from '../fx/goods-pieces.js';
import { missionOf } from '../stage/mission.js';
import { queueBehind } from './behind-stakes.js';
import { passesStakes } from './stakes-hold.js';
import { passesOver } from './low-fences.js';

const HEIGHT = 40;
// what flies off each look when it is struck, light and dark
const CHIPS = {
  stakes: [LAKE_COLORS.stake, LAKE_COLORS.stakeDark],
  gate: [LAKE_COLORS.picket, LAKE_COLORS.picketDark],
};
const CHIPS_AT = { blow: 5, break: 14 };
// a gate's boards fly in its own frames as it comes down
const BOARDED = ['gate'];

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

export function splinter(game, fence, count) {
  const [light, dark] = CHIPS[fence.look] ?? CHIPS.stakes;
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'chunk',
      x: fence.x + randomBetween(-6, 6),
      y: fence.y - randomBetween(8, 34),
      vx: randomBetween(-2.6, 2.6),
      vy: randomBetween(-3.4, -1),
      life: 50,
      maxLife: 50,
      color: i % 2 ? light : dark,
    });
  }
}

function comeDown(game, fence) {
  if (breaksInPieces(game)) {
    throwPieces(game, { ware: 'wood', x: fence.x, y: fence.y - 18, floor: fence.y, count: 12 });
  } else {
    splinter(game, fence, CHIPS_AT.break);
  }
}

export function strikeFence(game, fence) {
  if (isBroken(fence) || fence.cooldown > 0) {
    return;
  }

  Object.assign(fence, { hits: fence.hits + 1, cooldown: FENCE.cooldown, shake: FENCE.shake });
  const broken = isBroken(fence);
  if (broken) {
    fence.fellAt = game.tickCount;
  }

  if (!broken) {
    splinter(game, fence, CHIPS_AT.blow);
  } else if (!BOARDED.includes(fence.look)) {
    comeDown(game, fence);
  }

  shake(game, broken ? 3 : 1, broken ? 10 : 4);
  game.io.sfx(broken ? 'break' : 'blunt', false, { x: fence.x });
}

export function fencesIn(game, area) {
  return game.fences.filter((fence) => !isBroken(fence) && overlaps(area, fenceBox(fence)));
}

// whether stakes nobody has broken yet stand between two spots of the road
export const fenceBetween = ({ fences }, from, to) =>
  fences.some((fence) => !isBroken(fence) && (from - fence.x) * (to - fence.x) < 0);

// on a road whose stakes are drawn broad (`stakesHoldOff`) a raider beyond them from the heroes stops this far from
// their middle, clear of the wood he would else stand inside
function clearOf(game, fence, { side, x }) {
  const holdsOff = side === 'enemy' && fenceBetween({ fences: [fence] }, x, heroNear(game, x).x);

  return (holdsOff && missionOf(game).stakesHoldOff) || FENCE.halfWidth;
}

function stopAt(game, fighter, x) {
  fighter.x = x;
  fighter.vx = 0;
  if (missionOf(game).stakesHoldOff && fighter.side === 'enemy' && fighter.state === 'walk') {
    fighter.state = 'idle';
  }
}

// a fighter stays on the side of the stakes it was on, in the air or not, until they are broken;
// one set down well past them (a respawn, an ultimate, a partner rejoining) takes its new side
function holdBack(game, fence, fighter) {
  const sideNow = Math.sign(fighter.x - fence.x) || -1;
  const heldSide = fence.sides.get(fighter) ?? sideNow;
  const side = Math.abs(fighter.x - fence.x) > FENCE.reach ? sideNow : heldSide;
  const limit = fence.x + side * clearOf(game, fence, fighter);

  if (side < 0 ? fighter.x > limit : fighter.x < limit) {
    stopAt(game, fighter, limit);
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
    passesStakes(game, fence, fighter);
  if (isBy) {
    fence.sides.delete(fighter);
  }

  return isBy;
}

function holdAllBack(game, fence) {
  for (const fighter of game.fighters) {
    if (fighter.state !== 'ult' && !goesBy(game, fence, fighter)) {
      holdBack(game, fence, fighter);
    }
  }

  queueBehind(game, fence);
}

export function updateFences(game) {
  for (const fence of game.fences) {
    fence.cooldown = Math.max(0, fence.cooldown - 1);
    fence.shake = Math.max(0, fence.shake - 1);
    if (!isBroken(fence)) {
      holdAllBack(game, fence);
    }
  }
}
