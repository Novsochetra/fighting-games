import { startCoop } from '../../src/sim/coop/partner.js';
import { playFromStart } from '../../src/sim/stage/flow.js';
import { createTestGame } from './test-game.js';

// a run for two on the first road, the player as `hero` and the partner as `partner`
export function createCoopGame({
  hero = 'moss',
  partner = 'ember',
  settings = {},
  ...options
} = {}) {
  const game = createTestGame({ ...options, settings: { ...settings, hero } });
  startCoop(game, partner);
  playFromStart(game);

  return game;
}

export function pressFor(input, action) {
  input.pressed[action] = true;
  input.held[action] = true;
}

export function releaseFor(input, action) {
  input.held[action] = false;
}
