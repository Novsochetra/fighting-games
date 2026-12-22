import { clamp } from '../lib/scalar.js';

const HOLD_SECONDS = 0.18;
const ECHO_MS = 900;

const isFinger = ({ pointerType }) => pointerType === 'touch' || pointerType === 'pen';

export function createMouseStick() {
  const stick = { x: 0, y: 0, isDown: false, heldFor: 0, seen: false };

  return {
    stick,

    point: ({ clientX, clientY }, { innerWidth, innerHeight }) => {
      const reach = Math.min(innerWidth, innerHeight) * 0.46;
      stick.x = clamp((clientX - innerWidth / 2) / reach, -1.6, 1.6);
      stick.y = clamp((innerHeight * 0.44 - clientY) / reach, -1.6, 1.6);
      stick.seen = true;
    },

    press: () => Object.assign(stick, { isDown: true, heldFor: 0 }),

    release: () => {
      const wasTap = stick.isDown && stick.heldFor < HOLD_SECONDS;
      stick.isDown = false;

      return wasTap;
    },

    rest: () => Object.assign(stick, { x: 0, y: 0, isDown: false }),

    update: (seconds) => {
      stick.heldFor += seconds;
    },

    isBurning: () => stick.isDown && stick.heldFor >= HOLD_SECONDS,
  };
}

// A phone sends a mouse event after each touch; those echoes must not grab the stick.
export function createTouchMemory() {
  let last = -1e9;

  return {
    note: (event) => {
      last = isFinger(event) ? event.timeStamp : last;
    },

    isEcho: (event) => event.timeStamp - last < ECHO_MS,
  };
}

// Mouse events, not pointer events, for the buttons: a second button that joins the first sends no
// pointer event at all, and both must work together.
export function installMouse({ window, document, surface, hears }) {
  const touches = createTouchMemory();
  const unless = (act) => (event) => {
    if (!touches.isEcho(event)) {
      act(event);
    }
  };

  window.addEventListener('pointerdown', touches.note, true);
  window.addEventListener('pointerup', touches.note, true);
  window.addEventListener('mousemove', unless(hears.move));
  surface.addEventListener(
    'mousedown',
    unless((event) => {
      event.preventDefault();
      hears.press(event);
    }),
  );
  window.addEventListener('mouseup', unless(hears.release));
  window.addEventListener('contextmenu', (event) => event.preventDefault());
  document.addEventListener('mouseleave', hears.leave);
}

export function installFingers({ surface, hears }) {
  const only = (act) => (event) => {
    if (isFinger(event)) {
      act(event);
    }
  };

  surface.addEventListener('pointerdown', only(hears.press));
  surface.addEventListener('pointermove', only(hears.move));
  surface.addEventListener('pointerup', only(hears.release));
  surface.addEventListener('pointercancel', only(hears.leave));
}
