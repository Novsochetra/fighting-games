import { DECK_DEVIL } from '../deck-devils.js';

// a zone's `dustDevils` cross the deck of its boat from ahead, each as the lead hero comes to `at`
// (from the left wall), at `drift` world px a tick, drawing him to it by `pull`; `damage: 0` is one
// that only draws
export function layoutDeckDevils(devils, left) {
  const { speed, pull, hit } = DECK_DEVIL;

  return devils.map((devil) => ({
    at: left + devil.at,
    drift: devil.drift ?? speed,
    pull: devil.pull ?? pull,
    damage: devil.damage ?? hit.damage,
  }));
}
