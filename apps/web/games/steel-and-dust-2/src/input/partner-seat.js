import { isDown } from '../../../../packages/input/src/gamepad.js';

const START = 9;

// a pad by its slot and name: a phone pad has no slot of its own, so its name tells it apart
export const padKey = (pad) => `${pad.index}:${pad.id}`;

// who plays the second hero, and with what: a pad or a phone pad, known by its key, or the
// arrow-key half of the keyboard. Nothing until a run for two asks for its second player
export function createPartnerSeat() {
  const startHeld = new Map();
  const seat = { device: null, waiting: false, onJoin: null, picking: null };

  return Object.assign(seat, {
    wait(onJoin) {
      Object.assign(seat, { device: null, waiting: true, onJoin, picking: null });
      startHeld.clear();
    },

    take(device) {
      Object.assign(seat, { device, waiting: false });
      seat.onJoin?.(device);
    },

    leave() {
      Object.assign(seat, { device: null, waiting: false, onJoin: null, picking: null });
    },

    usesKeys: () => seat.device?.kind === 'keys',

    padOf(pads) {
      const key = seat.device?.kind === 'pad' ? seat.device.key : null;

      return key ? (pads.find((pad) => pad && padKey(pad) === key) ?? null) : null;
    },

    // a START already held as the wait began takes no seat: it was pressed for something else
    watch(pads) {
      const waited = seat.waiting;
      for (const pad of pads) {
        if (!seat.waiting || !pad?.connected || pad.mapping !== 'standard') {
          continue;
        }

        const key = padKey(pad);
        const down = isDown(pad, START);
        if (down && startHeld.get(key) === false) {
          seat.take({ kind: 'pad', key, name: pad.id });
        }

        startHeld.set(key, down);
      }

      return waited && !seat.waiting;
    },
  });
}
