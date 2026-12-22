import { describe, expect, it } from 'vitest';
import { createCoopGame, pressFor, releaseFor } from '../../support/coop-game.js';
import { runTicks } from '../../support/test-game.js';

// Bug: in a run for two the heroes shoved each other apart like raiders do, so one hero walking
// past the other pushed them along, and neither could step through to a raider on the far side.
// Heroes of one run now pass through each other; raiders still keep their distance from them
describe('two heroes on one road', () => {
  it('lets the partner walk straight through the player, who is not pushed', () => {
    const game = createCoopGame();
    const { player, partner } = game;
    partner.x = player.x - 30;
    const playerX = player.x;
    pressFor(game.coop.input, 'right');
    runTicks(game, 40);
    releaseFor(game.coop.input, 'right');
    expect(partner.x).toBeGreaterThan(playerX + 20);
    expect(player.x).toBe(playerX);
  });
});
