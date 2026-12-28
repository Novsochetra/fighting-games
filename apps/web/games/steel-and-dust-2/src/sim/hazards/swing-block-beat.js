import { SWING_BLOCK } from '../../data/swing-blocks.js';
import { smoothstep } from '../../lib/math.js';

const { rest, haul, swing, back, period, fade, length, pulley } = SWING_BLOCK;
const TURN = Math.PI * 2;

export const SWING_BEAT = rest + haul + swing;

export function swingPhase(time) {
  if (time < rest) {
    return { phase: 'rest', at: time };
  }

  return time < rest + haul
    ? { phase: 'haul', at: time - rest }
    : { phase: 'swing', at: time - rest - haul };
}

const swungAt = (at) => -back * Math.exp(-at / fade) * Math.cos((at / period) * TURN);

// degrees from hanging straight, to the left below 0. What is left of the last swing runs on
// through the rest, so it never stops short
export function swingAngle(time) {
  const { phase, at } = swingPhase(time);
  if (phase === 'swing') {
    return swungAt(at);
  }

  if (phase === 'rest') {
    return swungAt(swing + at);
  }

  const share = (at + 1) / haul;

  return -back * smoothstep(share);
}

// degrees a tick, to the right over 0
export const swingSpeed = (time) =>
  swingPhase(time).phase === 'swing' ? swingAngle(time) - swingAngle(time - 1) : 0;

export function stoneSpot(block) {
  const turn = (swingAngle(block.time) * Math.PI) / 180;

  return {
    x: block.x + Math.sin(turn) * length,
    y: block.y - pulley + Math.cos(turn) * length,
  };
}
