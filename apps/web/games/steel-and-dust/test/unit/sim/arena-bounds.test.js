import { describe, expect, it } from 'vitest';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { createPlayingGame } from '../../support/test-game.js';

function lockedScreen() {
  const game = createPlayingGame();
  game.arena = { left: 100, right: 484 };

  return game;
}

const enemy = (def, scale = 1) => ({ side: 'enemy', entering: false, x: 300, scale, def });

describe('the edges a fighter is held inside', () => {
  it('hold a raider a step inside the screen', () => {
    expect(arenaBounds(lockedScreen(), enemy({}))).toEqual({ min: 106, max: 478 });
  });

  it("hold a boss half his body's width inside, at his scale", () => {
    expect(arenaBounds(lockedScreen(), enemy({ boss: true }, 1.5))).toEqual({ min: 136, max: 448 });
  });

  it('keep a long boss walking in until all of him is inside, so the edge never throws him on', () => {
    const game = lockedScreen();
    const long = { ...enemy({ boss: true, halfWidth: 60 }, 1.25), entering: true, x: 120 };
    arenaBounds(game, long);
    expect(long.entering).toBe(true);

    long.x = 180;
    arenaBounds(game, long);
    expect(long.entering).toBe(false);
  });

  it('keep a boss rising out of the water coming in until he is up, inside the screen or not', () => {
    const game = lockedScreen();
    const rising = { ...enemy({ boss: true, halfWidth: 60 }, 1.25), entering: true, surfacing: 3 };
    arenaBounds(game, rising);
    expect(rising.entering).toBe(true);

    rising.surfacing = 0;
    arenaBounds(game, rising);
    expect(rising.entering).toBe(false);
  });

  it('hold a long boss by the half width his body gives, so his snout and tail stay in sight', () => {
    const long = enemy({ boss: true, halfWidth: 60 }, 1.25);

    expect(arenaBounds(lockedScreen(), long)).toEqual({ min: 175, max: 409 });
  });
});
