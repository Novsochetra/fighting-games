// a flier's wings beat on through whatever he does in the air, a frame of his idle strip this long
const WING_TICKS = 5;
// struck out of the air he reels with his wings flung wide, and catches the wind as he drops
const REEL_FRAME_BY_SPEED = [
  [-0.6, 0],
  [1.6, 1],
];
const DROPPING_FRAME = 2;

export const wingFrame = ({ animTime }, sprite) => [
  'idle',
  Math.floor(animTime / WING_TICKS) % sprite.strips.idle.frames,
];

// he beats them on through a move that says so, and where he rests with nothing under his feet
export const beatsWings = ({ move, ai }) =>
  Boolean(move.flaps || (ai?.hangs && move.onStone && move.strip !== 'attack'));

export function reelFrame({ vy }) {
  const match = REEL_FRAME_BY_SPEED.find(([below]) => vy < below);

  return ['hurt', match ? match[1] : DROPPING_FRAME];
}
