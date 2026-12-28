import { blockHit } from './block-hit.js';
import { strikeCrate } from './crate-shield.js';
import { blocksHit } from './guard.js';

// what he holds meets the blow before the man does, a crate or a guard; null when it gets past
export function meetGuard(game, hit) {
  if (strikeCrate(game, hit)) {
    return true;
  }

  return blocksHit(hit.attacker, hit.target, hit.move) ? blockHit(game, hit) : null;
}
