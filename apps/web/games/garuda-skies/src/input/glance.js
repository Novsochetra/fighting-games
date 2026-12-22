import { approach, clamp } from '../lib/scalar.js';

const LINGER_SECONDS = 0.6;
const RETURN_RATE = 4;

// `look` is how far the finger went, in shares of the screen's short side, y down.
export function createGlance() {
  const look = { x: 0, y: 0 };
  let finger = null;
  let idleFor = 0;

  return {
    look,

    press: ({ pointerId, clientX, clientY }) => {
      finger ??= { pointerId, clientX, clientY };
    },

    move: ({ pointerId, clientX, clientY }, { innerWidth, innerHeight }) => {
      if (finger?.pointerId !== pointerId) {
        return;
      }

      const span = Math.min(innerWidth, innerHeight);
      look.x = clamp(look.x + (clientX - finger.clientX) / span, -1, 1);
      look.y = clamp(look.y + (clientY - finger.clientY) / span, -1, 1);
      finger = { pointerId, clientX, clientY };
    },

    release: ({ pointerId }) => {
      if (finger?.pointerId === pointerId) {
        finger = null;
        idleFor = 0;
      }
    },

    rest: () => {
      finger = null;
      Object.assign(look, { x: 0, y: 0 });
    },

    update: (seconds) => {
      idleFor += seconds;
      if (!finger && idleFor > LINGER_SECONDS) {
        look.x = approach(look.x, 0, RETURN_RATE, seconds);
        look.y = approach(look.y, 0, RETURN_RATE, seconds);
      }
    },
  };
}
