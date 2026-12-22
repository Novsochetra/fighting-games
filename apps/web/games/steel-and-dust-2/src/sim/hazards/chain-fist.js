import { enemySpriteFrame } from '../enemy-animation.js';
import { bodyPoint } from '../fighters/body-point.js';

// where the chain leaves his fist on each frame that holds it, in his own units (body-point.js)
export const FIST_ON_FRAME = {
  3: { ahead: 33, up: 28 },
  4: { ahead: 20, up: 21 },
  5: { ahead: 13, up: 16 },
};

// a thrower with a hook of his own (`hook`, temple-raiders.js) holds it where his frames do; the
// throwing frame, 3, stands in for one that holds none
export function fistAt(thrower, frame) {
  const fists = thrower.def.hook?.fist ?? FIST_ON_FRAME;

  return bodyPoint(thrower, fists[frame] ?? fists[3]);
}

export function fistOf(thrower) {
  const [, frame] = enemySpriteFrame(thrower);

  return fistAt(thrower, frame);
}
