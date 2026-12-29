import { turnRing } from './ring.js';

// how far he sways up and down as he hangs, and how soon he is still for a blow
const SWAYS = 2.5;
const STILLS = 0.14;

// what goes on whatever he does: he sways as he hangs, and the pieces of his ring turn or fall
export function settle(game, boss, options) {
  const { duel } = boss;
  duel.sway += ((duel.sways ? SWAYS : 0) - duel.sway) * STILLS;
  turnRing(game, boss, options);
}
