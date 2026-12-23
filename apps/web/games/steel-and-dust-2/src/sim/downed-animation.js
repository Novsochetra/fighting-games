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
const RISE_TICKS = 6;

// one who drops what he carries as he is knocked out (a Thorn Bearer his hurdle) has a second strip in
// the same poses, `fall`, for when he is thrown and gets up again with it
const downStrip = ({ state }, sprite) => (state !== 'ko' && sprite.strips.fall ? 'fall' : 'ko');

// his body springs once as he falls dead: a sheet with a `springFrame` never goes back past that one for it, as its
// first frame in the air has him on his feet again
export function airFrame(fighter, sprite) {
  const match = AIR_FRAME_BY_SPEED.find(([below]) => fighter.vy < below);
  const first = fighter.koBounced ? (sprite.springFrame ?? 0) : 0;
  const name = downStrip(fighter, sprite);

  return [name, Math.min(lastFrame(sprite, name), Math.max(first, match ? match[1] : 4))];
}

export function groundFrame(fighter, sprite) {
  const name = downStrip(fighter, sprite);
  const [, frame] = play(fighter, sprite, [name, 4, false]);

  return [name, Math.min(lastFrame(sprite, name), FIRST_GROUND_FRAME + frame)];
}

// the fall played backwards; a sheet with a `rise` ends on the crouches that names, a strip and its
// frames, or he would stand up out of lying flat from one frame to the next
export function getupFrame(fighter, sprite) {
  const [crouch, ...crouches] = sprite.rise ?? [];
  const ticks = crouch ? GETUP_TICKS - RISE_TICKS : GETUP_TICKS;
  if (fighter.stateTime >= ticks && crouch) {
    const risen = (fighter.stateTime - ticks) / RISE_TICKS;

    return [crouch, crouches[Math.min(crouches.length - 1, Math.floor(risen * crouches.length))]];
  }

  const name = downStrip(fighter, sprite);
  const last = lastFrame(sprite, name);
  const span = last - FIRST_GROUND_FRAME + 1;

  return [
    name,
    Math.max(FIRST_GROUND_FRAME, last - Math.floor((fighter.stateTime / ticks) * span)),
  ];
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
