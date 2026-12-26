import { BREAKS } from '../../sim/bosses/false-naga-breaks.js';

// the pool carries it, so it never stands quite still: up and down a pixel, in whole pixels, as one of
// its own is one of the screen's
const CARRIED = { ticks: 72, high: 1 };
// the ticks of a slap in which its blades hold it to the stones
const HELD = [48, 76];
// deeper than this it is on its way down or up
const UNDER_WAY = 8;

function isCarried({ pool, move, moveTime, yielding }) {
  const isHeld = Boolean(move?.slaps) && moveTime >= HELD[0] && moveTime < HELD[1];

  return !pool.leap && !pool.lean && !yielding && !(pool.sunk > UNDER_WAY) && !isHeld;
}

// as it holds still before it strikes it sinks a pixel and comes up again: in its bite and in its tail's blow
const HOLDS_BITE = [13, 23];
const HOLDS_TAIL = [28, 38];

function drawsBreath({ move, moveTime }) {
  const [from, until] = move?.slaps ? HOLDS_TAIL : HOLDS_BITE;

  return Boolean(move?.teeth || move?.slaps) && moveTime >= from && moveTime < until;
}

export function breathOf(fighter, tick) {
  if (!isCarried(fighter)) {
    return 0;
  }

  if (drawsBreath(fighter)) {
    return 1;
  }

  const { ticks, high } = CARRIED;

  return Math.round(Math.sin((tick / ticks) * Math.PI * 2) * high) || 0;
}

// it shakes for so many ticks as it gathers before it lets go, and with each jolt as it breaks
const GATHERS = 12;
const JOLTED = 9;

function beatsToCome({ move, moveTime }) {
  const beats = move.columns?.beats ?? [move.startup];

  return beats.some((beat) => moveTime >= beat - GATHERS && moveTime < beat);
}

const isGathering = ({ state, move, pool }) =>
  state === 'attack' && Boolean(move?.hitbox || move?.columns) && !move.leaps && !pool.swim;

const isJolted = ({ yielding }) =>
  yielding?.phase === 'falseNagaJolts' &&
  BREAKS.some(([at]) => yielding.time >= at && yielding.time < at + JOLTED);

export function trembleOf(fighter, tick) {
  const isShaken = isJolted(fighter) || (isGathering(fighter) && beatsToCome(fighter));

  return isShaken ? ((tick >> 1) & 1) * 2 - 1 : 0;
}
