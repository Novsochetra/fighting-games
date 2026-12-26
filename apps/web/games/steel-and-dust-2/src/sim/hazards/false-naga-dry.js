import { bankOf } from '../bosses/false-naga-bank.js';
import { pavingOf } from '../bosses/false-naga-places.js';

const SLOT = 32;
export const SLOTS = 6;
// the bank past the pool boils as the paving does, and so does the step in the water before it
const BANK_SLOTS = 4;

const stretchesOf = ({ left, right }, count) =>
  Array.from({ length: count }, (_, slot) => ({
    slot,
    left: left + slot * SLOT,
    right: Math.min(right, left + (slot + 1) * SLOT),
  }));

export function stretchesIn(game) {
  const bank = bankOf(game);

  return {
    paving: stretchesOf(pavingOf(game), SLOTS),
    bank: stretchesOf(bank, BANK_SLOTS),
    step: { slot: BANK_SLOTS, left: bank.step, right: bank.left },
  };
}

// two of the six stay dry, and the next round the two beside them
export const isDry = (slot, round) => slot % 3 === round % 3;

const LIGHTS_UP = 12;

// the next round's dry stretches light up (`lit`, 0 to 1) from the moment the round before has fallen,
// on one of the ticks `over`
function lightOn(stretches, { first, over }, time) {
  const next = over.findIndex((end) => time < end);
  const round = next < 0 ? over.length : next;
  const from = over[round - 1] ?? first;
  const comes = Math.max(0, Math.min(1, (time - from) / LIGHTS_UP));

  return stretches.map(({ slot, left, right }) => {
    const now = round < over.length && isDry(slot, round) ? comes : 0;
    const was = round > 0 && isDry(slot, round - 1) ? 1 - comes : 0;

    return { left, right, lit: now + was };
  });
}

export function litFloors(game, rounds, time) {
  const { paving, bank } = stretchesIn(game);

  return [
    { ...pavingOf(game), stretches: lightOn(paving, rounds, time) },
    { ...bankOf(game), stretches: lightOn(bank, rounds, time) },
  ];
}
