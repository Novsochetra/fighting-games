import { HANGS, hairOf, isMidTurn, turningFrame } from './ap-turning.js';

const TRAILS = 2;
const STREAMS = 3;
const STEP = 4;
// how fast she goes the way she looks before it streams, and how slow before it falls again
const PACE = { setsOff: 0.5, comesToRest: 0.25 };
// so near the end of a glide she lets it fall, so the move after it begins with her hair at rest
const ARRIVES = 40;
const IDLE_TICKS = 12;
const WALK_TICKS = 8;
// a beaten one hangs still that long before her strip goes on
const BOWS = 8;
const DRIFTS = new Set(['idle', 'walk']);

const isDrifting = ({ state, yielding }) => DRIFTS.has(state) && !yielding;

// falling as steep as this, so many pixels a pixel along, all of her lies along her way down
const PLUNGES = { from: 0.7, ticks: 4 };

export const isMidSwoop = ({ move, moveTime }) =>
  move?.beats === 'swoop' && moveTime >= move.startup;

// `left` is how far she still has to glide
export function comeToRest(boss, left = Infinity) {
  hairOf(boss).arrives = left < ARRIVES;
}

function goalOf(boss, { level, turns, arrives }) {
  const ahead = boss.vx * boss.facing;
  const enough = level > HANGS ? PACE.comesToRest : PACE.setsOff;
  const isGliding = boss.state === 'walk' && !turns && !arrives && !isMidTurn(boss);

  return isGliding && ahead > enough ? STREAMS : HANGS;
}

function setLevel(boss, hair, level) {
  Object.assign(hair, { level, since: boss.animTime });
  if (level === HANGS) {
    hair.rests++;
  }
}

function stepTo(boss, hair, goal) {
  if (goal !== hair.level && boss.animTime - hair.since >= STEP) {
    setLevel(boss, hair, hair.level + Math.sign(goal - hair.level));
  }
}

// every tick: a swoop leaves her hair trailing, and a blow has frames of its own for how it flies
export function trailHair(boss) {
  const hair = hairOf(boss);
  if (isMidSwoop(boss)) {
    setLevel(boss, hair, TRAILS);
  } else if (boss.state === 'hurt' || boss.move?.exposed) {
    setLevel(boss, hair, HANGS);
  } else {
    stepTo(boss, hair, goalOf(boss, hair));
  }

  if (isDrifting(boss)) {
    // a second blow starts its strip again
    boss.spriteName = null;
  } else if (hair.level === HANGS) {
    hair.since = boss.animTime;
  }
}

const setOff = (level) => ['setOff', Math.min(level, TRAILS) - 1];

function driftingFrame(boss, { strips }) {
  const { level, since, rests } = hairOf(boss);
  const time = boss.animTime - since;
  if (level === STREAMS) {
    return ['walk', Math.floor(time / WALK_TICKS) % strips.walk.frames];
  }

  if (level > HANGS) {
    return setOff(level);
  }

  // every other rest starts half way round, so the blink there is seen in a short one too
  const { frames } = strips.idle;
  const from = rests % 2 ? frames / 2 : 0;

  return ['idle', (from + Math.floor(time / IDLE_TICKS)) % frames];
}

function isBeginning({ move, moveTime, yielding }) {
  if (yielding) {
    return (yielding.since ?? 0) < BOWS;
  }

  return Boolean(move?.frameAt) && !move.exposed && moveTime <= move.frameAt[1];
}

// beaten, she plays her `yield` strip through once and keeps its last frame till the road is left
function beatenFrame({ yielding, def }, { strips }) {
  const { frames } = strips.yield;
  const share = yielding.phase === 'rest' ? 1 : (yielding.since ?? 0) / def.yields.ticks;

  return ['yield', Math.min(frames - 1, Math.floor(share * frames))];
}

// her frame while she drifts, and at the start of what she comes to with her hair still on its way;
// null while her move has a frame of its own
export function floatingFrame(boss, sprite) {
  const turning = turningFrame(boss);
  if (turning) {
    return turning;
  }

  if (isDrifting(boss)) {
    return driftingFrame(boss, sprite);
  }

  if (isMidSwoop(boss) && boss.ai.swoop?.falls > PLUNGES.from) {
    return ['plunge', Math.floor(boss.moveTime / PLUNGES.ticks) % sprite.strips.plunge.frames];
  }

  const { level } = hairOf(boss);
  if (level > HANGS && isBeginning(boss)) {
    return setOff(level);
  }

  return boss.yielding ? beatenFrame(boss, sprite) : null;
}
