import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
import { spawnPiece } from '../../../src/sim/items/loot-pieces.js';
import { inHisCourt } from '../../support/garuda-court.js';
import { playWhile } from '../../support/krut-arena.js';

// half a hero, as he is drawn
const HALF = 14;

function inTheCourt() {
  const met = inHisCourt({ hero: 324, at: 90 });

  return { ...met, right: met.left + VIEW_WIDTH };
}

function runRight(met, ticks) {
  met.game.input.held.right = true;
  playWhile(met, () => true, { most: ticks });
}

describe("the right end of Garuda's court", () => {
  it('shows a hero who runs up to it whole', () => {
    const met = inTheCourt();
    runRight(met, 120);

    const room = met.right - met.game.player.x;
    expect(room).toBeGreaterThanOrEqual(HALF);
    expect(room).toBeLessThan(HALF + 6);
  });

  it('keeps no coin from him', () => {
    const met = inTheCourt();
    const { game, right } = met;
    spawnPiece(game, { kind: 'coin', x: right - 6, y: GROUND_Y - 10, vx: 0, vy: -1 });
    playWhile(met, () => true, { most: 60 });

    const [coin] = game.loot;
    expect(coin.x).toBeGreaterThan(right - 40);
    runRight(met, 120);
    expect(game.loot).not.toContain(coin);
  });
});
