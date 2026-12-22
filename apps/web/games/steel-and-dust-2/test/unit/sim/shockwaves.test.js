import { describe, expect, it } from 'vitest';
import { spawnShockwave } from '../../../src/sim/hazards/shockwaves.js';
import { createPlayingGame } from '../../support/test-game.js';

const fighterOf = (def) => ({ side: 'enemy', x: 300, y: 184, scale: 1.25, def });

describe("a slam's shockwaves", () => {
  it('leave a long body from its snout and its tail, not up through its belly', () => {
    const game = createPlayingGame();
    spawnShockwave(game, fighterOf({ boss: true, halfWidth: 60 }));

    expect(game.shockwaves.map((wave) => wave.x)).toEqual([225, 375]);
  });

  it('leave any other body a step either side of its feet', () => {
    const game = createPlayingGame();
    spawnShockwave(game, fighterOf({ boss: true }));

    expect(game.shockwaves.map((wave) => wave.x)).toEqual([285, 315]);
  });
});
