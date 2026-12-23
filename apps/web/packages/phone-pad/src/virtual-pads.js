import { BUTTON_COUNT, isHeld } from './buttons.js';

const NO_AXES = Object.freeze([0, 0, 0, 0]);

export const phonePadId = (slot) => `Phone pad ${slot}`;

function gamepadOf(slot, mask, timestamp) {
  const buttons = Array.from({ length: BUTTON_COUNT }, (_, index) => {
    const pressed = isHeld(mask, index);

    return { pressed, touched: pressed, value: pressed ? 1 : 0 };
  });

  return {
    id: phonePadId(slot),
    index: -1,
    connected: true,
    mapping: 'standard',
    buttons,
    axes: NO_AXES,
    timestamp,
    vibrationActuator: null,
  };
}

// each phone as a standard gamepad. A tap the network brings in with its release, between two of
// the game's reads, still shows down on the next read, as a game reads its pads once a frame
export function createPhonePads({ now = () => performance.now() } = {}) {
  const phones = new Map();

  function set(slot, mask) {
    const phone = phones.get(slot) ?? { mask: 0, unread: 0 };
    phone.unread |= mask & ~phone.mask;
    phone.mask = mask;
    phones.set(slot, phone);
  }

  function read() {
    const time = now();

    return [...phones].map(([slot, phone]) => {
      const shown = phone.mask | phone.unread;
      phone.unread = 0;

      return gamepadOf(slot, shown, time);
    });
  }

  return { set, drop: (slot) => phones.delete(slot), read, size: () => phones.size };
}

// the pads a game reads: its real ones first, then the phones, so a pad in hand comes first
export function withPhonePads(navigator, phonePads) {
  return {
    getGamepads() {
      const real = navigator.getGamepads ? [...navigator.getGamepads()] : [];

      return [...real, ...phonePads.read()];
    },
  };
}
