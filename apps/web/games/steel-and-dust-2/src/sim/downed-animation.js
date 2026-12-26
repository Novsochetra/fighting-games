import { hopOf, restStrip } from './bosses/pair-home.js';
import { lastFrame, play, timelineFrame } from './strip-play.js';

// the ko strip: frame 0 stands, 1-4 fly backward, the rest land and lie still
const FIRST_GROUND_FRAME = 5;
const AIR_FRAME_BY_SPEED = [
  [-1.5, 1],
  [0, 2],
  [1.5, 3],
];
const GETUP_TICKS = 16;

export function airFrame(fighter, sprite) {
  const match = AIR_FRAME_BY_SPEED.find(([below]) => fighter.vy < below);

  return ['ko', Math.min(lastFrame(sprite, 'ko'), match ? match[1] : 4)];
}

export function groundFrame(fighter, sprite) {
  const [, frame] = play(fighter, sprite, ['ko', 4, false]);

  return ['ko', Math.min(lastFrame(sprite, 'ko'), FIRST_GROUND_FRAME + frame)];
}

export function getupFrame(fighter, sprite) {
  const last = lastFrame(sprite, 'ko');
  const span = last - FIRST_GROUND_FRAME + 1;
  const risen = Math.floor((fighter.stateTime / GETUP_TICKS) * span);

  return ['ko', Math.max(FIRST_GROUND_FRAME, last - risen)];
}

function restFrame(fighter, sprite) {
  const { resting } = fighter;
  const hop = hopOf(resting);

  return hop
    ? [hop.strip, timelineFrame(hop, resting.time)]
    : play(fighter, sprite, restStrip(resting));
}

export function fallenFrame(fighter, sprite) {
  if (fighter.resting) {
    return restFrame(fighter, sprite);
  }

  return fighter.airborne ? airFrame(fighter, sprite) : groundFrame(fighter, sprite);
}
