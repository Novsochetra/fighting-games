import { TICK_MS } from '../../../src/config.js';

// the game's frame loop asks the page for each frame again, so a wrapped requestAnimationFrame
// takes over from the next frame on: the game keeps its own clock, fed a time that can stop, step
// one tick or run faster, and the tour steers just before each frame's ticks
const LONGEST_FRAME_MS = 100;

export const SPEEDS = [1, 2, 3, 4];

export function advanceTime(time, now) {
  if (time.lastReal === null) {
    Object.assign(time, { lastReal: now, virtual: now });
    return false;
  }

  const elapsed = Math.min(LONGEST_FRAME_MS, now - time.lastReal);
  time.lastReal = now;

  if (time.steps > 0) {
    time.steps--;
    time.virtual += TICK_MS;
    return true;
  }

  if (!time.paused) {
    time.virtual += elapsed * time.speed;
  }

  return !time.paused;
}

// the autopilot counts frames to tell that the hero is stuck, so it steers only the ones in which the
// game's time moves: on a paused tour it would step him on every few seconds
export function createTimeControl(win, { steer, onFrame }) {
  const time = { speed: 1, paused: false, steps: 0, lastReal: null, virtual: null };
  const requestFrame = win.requestAnimationFrame.bind(win);

  win.requestAnimationFrame = (callback) =>
    requestFrame((now) => {
      if (advanceTime(time, now)) {
        steer();
      }

      onFrame();
      callback(time.virtual);
    });

  return time;
}
