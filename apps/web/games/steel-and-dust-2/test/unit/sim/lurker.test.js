import { describe, expect, it } from 'vitest';
import { lurker } from '../../../src/sim/brains/enemy/lurker.js';
import { createPlayingGame } from '../../support/test-game.js';

const BOSS = { boss: true, halfWidth: 60, speed: 0.7 };

function lurking(x) {
  const game = createPlayingGame();
  game.arena = { left: 100, right: 484 };
  const boss = { side: 'enemy', entering: false, x, scale: 1.25, facing: -1, def: BOSS, vx: 0 };

  return { game, boss };
}

describe('a lurker', () => {
  it('backs off a hero who comes close, as a bull does', () => {
    const { game, boss } = lurking(300);
    lurker(boss, { game, distance: 40, pace: 1 });

    expect(boss).toMatchObject({ state: 'walk', walkDirection: -1 });
  });

  it('lies still with his tail at the edge, not walking on the spot', () => {
    const { game, boss } = lurking(484 - 75);
    lurker(boss, { game, distance: 40, pace: 1 });

    expect(boss.state).toBe('idle');
  });

  it('closes on a hero far away', () => {
    const { game, boss } = lurking(300);
    lurker(boss, { game, distance: 200, pace: 1 });

    expect(boss).toMatchObject({ state: 'walk', walkDirection: 1 });
  });
});
