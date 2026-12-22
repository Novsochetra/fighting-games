import { wrapX } from './motion.js';

// which picture of a loop shows on a tick: each stands `period` ticks, a repeated name resting it
export function playingFrame({ frames, period = 8, phase = 0 }, tick) {
  return frames[wrapX(Math.floor((tick + phase) / period), frames.length)];
}
