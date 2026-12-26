import { FALLING_PLANKS } from '../../../data/lake-hazards.js';
import { SPAN_BREAKING } from '../../../data/span-breaking.js';
import { heroesOf } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { onScreen } from '../../fighters/arena-bounds.js';
import { releaseToken } from '../../fighters/tokens.js';
import { postAt } from '../../hazards/beaten-spans.js';
import { bridgeOf } from '../../hazards/bridge-planks.js';
import { isBroken } from '../../hazards/fences.js';
import { passesStakes } from '../../hazards/stakes-hold.js';
import { STEP_UP, floorBelow, platformUnder } from '../../stage/terrain.js';
import { standStill, walk } from './movement.js';

const STRIDE = 4;
const ARRIVED = 1;
const EDGE = 8;
const HALF = FALLING_PLANKS.width / 2;
const GOING = new Set(['shaking', 'falling']);

const isFencedOff = (game, raider, toX) =>
  game.fences.some(
    (fence) =>
      !isBroken(fence) &&
      (fence.x - raider.x) * (fence.x - toX) < 0 &&
      !passesStakes(game, fence, raider),
  );

function canWalkTo(game, raider, { x: toX, plank }) {
  const { terrain } = game;
  const side = Math.sign(toX - raider.x);
  let { y } = raider;
  for (let x = raider.x; side * (toX - x) > 0; x += side * STRIDE) {
    const floor = floorBelow(terrain, x, y - STEP_UP);
    if (Math.abs(floor - y) > STEP_UP) {
      return false;
    }

    y = floor;
  }

  const floor = floorBelow(terrain, toX, y - STEP_UP);
  const isFirm = platformUnder(terrain, toX, floor)?.kind !== 'fallingPlanks';

  return isFirm && Math.abs(floor - plank.y) <= STEP_UP && !isFencedOff(game, raider, toX);
}

const isTaken = (game, plank, raider) =>
  game.fighters.some(
    (other) => other !== raider && other.ai.span === plank && other.state !== 'ko',
  );

const isOver = (plank, { x, y }) => Math.abs(x - plank.x) <= HALF && y <= plank.y;

// a run of spans is there for a hero to cross as each drops behind him, so it stays whole for him: the
// Span Breaker beats at it only while one is out on it
function isKeptWhole(game, plank) {
  const bridge = bridgeOf(game.fallingPlanks, plank);

  return (
    bridge.length > 1 && !heroesOf(game).some((hero) => bridge.some((one) => isOver(one, hero)))
  );
}

const isWork = (game, plank, raider) =>
  plank.state === 'whole' && !isKeptWhole(game, plank) && !isTaken(game, plank, raider);

function findWork(game, raider) {
  const gapTo = ({ x }) => Math.abs(x - raider.x);
  const posts = game.fallingPlanks
    .filter((plank) => isWork(game, plank, raider))
    .map((plank) => postAt(plank, raider))
    .filter((post) => gapTo(post) <= SPAN_BREAKING.reach && onScreen(game, post.x, EDGE) === post.x)
    .sort((first, second) => gapTo(first) - gapTo(second));

  return posts.find((post) => canWalkTo(game, raider, post)) ?? null;
}

// a blow takes him off his work and turns him on the hero for a while
function isCross(game, { ai, hp, maxHp }) {
  if (hp < (ai.hpAtWork ?? maxHp)) {
    ai.crossUntil = game.tickCount + SPAN_BREAKING.cross;
  }

  ai.hpAtWork = hp;

  return game.tickCount < (ai.crossUntil ?? 0);
}

// while an old span stands within his reach he goes and beats it down, leaving the hero, and his
// turn to strike him, to the others; then he stands back and watches it go, unless a blow finds him
export function tryBreakingSpan(game, raider) {
  const cross = isCross(game, raider);
  if (!cross && GOING.has(raider.ai.span?.state)) {
    standStill(raider);
    return true;
  }

  const post = cross ? null : findWork(game, raider);
  raider.ai.span = post?.plank ?? null;
  if (!post) {
    return false;
  }

  releaseToken(game, raider);
  const gap = post.x - raider.x;
  if (Math.abs(gap) > ARRIVED) {
    raider.facing = Math.sign(gap);
    walk(raider, 1, Math.min(1, Math.abs(gap) / raider.def.speed));
    return true;
  }

  raider.facing = post.facing;

  return startMove(game, raider, raider.def.spanMove);
}
