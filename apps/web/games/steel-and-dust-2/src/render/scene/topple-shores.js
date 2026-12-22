import { floorBelow } from '../../sim/stage/terrain.js';

const FALL_TICKS = 9;
const FRAMES = { standing: 0, tipping: 1, down: 2 };

export function shoreFrame({ standing, time }) {
  if (standing) {
    return FRAMES.standing;
  }

  return time < FALL_TICKS ? FRAMES.tipping : FRAMES.down;
}

// how far a timber that is down reaches either side of its foot
const LIES = [-24, 38];

// one knocked off a stump narrower than it is long goes over the side with whatever it held
export const lodged = (shore, { terrain, direction }) =>
  shore.standing ||
  shore.time < FALL_TICKS ||
  LIES.every((across) => floorBelow(terrain, shore.x + direction * across, shore.y) <= shore.y);

// a strip of its own (`over`) shows where it goes, and its last frame how it stays there
export const overFrame = ({ time }, { frames, every }) =>
  Math.min(frames - 1, Math.floor((time - FALL_TICKS) / every));
