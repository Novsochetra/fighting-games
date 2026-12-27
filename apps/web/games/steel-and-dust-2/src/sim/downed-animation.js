import { hopOf, restStrip } from './bosses/pair-home.js';
import { getupTicks } from './fighters/getup-ticks.js';
import { reelFrame } from './flier-frames.js';
import { lastFrame, play, timelineFrame } from './strip-play.js';

// the ko strip: frame 0 stands, 1-4 fly backward, the rest land and lie still
const FIRST_GROUND_FRAME = 5;
const AIR_FRAME_BY_SPEED = [
  [-1.5, 1],
  [0, 2],
  [1.5, 3],
];

// a raider whose shield leaves him when he is knocked out has a strip of himself without it
const fallStrip = (fighter, sprite) =>
  fighter.state === 'ko' && sprite.strips.dead ? 'dead' : 'ko';

export function airFrame(fighter, sprite) {
  if (fighter.def?.flies) {
    return reelFrame(fighter);
  }

  const name = fallStrip(fighter, sprite);
  // one with a `dead` strip bounces flat on his back, never half upright again
  if (name === 'dead' && fighter.koBounced) {
    return [name, FIRST_GROUND_FRAME];
  }

  const match = AIR_FRAME_BY_SPEED.find(([below]) => fighter.vy < below);

  return [name, Math.min(lastFrame(sprite, name), match ? match[1] : 4)];
}

export function groundFrame(fighter, sprite) {
  const name = fallStrip(fighter, sprite);
  const [, frame] = play(fighter, sprite, [name, 4, false]);

  return [name, Math.min(lastFrame(sprite, name), FIRST_GROUND_FRAME + frame)];
}

export function getupFrame(fighter, sprite) {
  const share = fighter.stateTime / getupTicks(fighter);
  if (sprite.strips.getup) {
    const { frames } = sprite.strips.getup;

    return ['getup', Math.min(frames - 1, Math.floor(share * frames))];
  }

  const last = lastFrame(sprite, 'ko');
  const span = last - FIRST_GROUND_FRAME + 1;
  const risen = Math.floor(share * span);

  return ['ko', Math.min(last, Math.max(FIRST_GROUND_FRAME, last - risen))];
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
