import { createPhonePads, withPhonePads } from '../../../../packages/phone-pad/src/virtual-pads.js';

// the phones the page reads, with no live service: a test tells the panel how the room stands
// (`tell`) and holds buttons on a phone (`pads.set`)
export function createTestPhones() {
  const pads = createPhonePads();
  const listeners = new Set();
  const phones = {
    pads,
    opened: 0,
    navigator: withPhonePads({ getGamepads: () => [] }, pads),

    open(listener) {
      phones.opened += 1;
      listeners.add(listener);

      return null;
    },

    stopListening: (listener) => listeners.delete(listener),
    tell: (state) => listeners.forEach((listener) => listener(state)),
  };

  return phones;
}
