import { afterEach, describe, expect, it } from 'vitest';
import { thinkMelee } from '../../../../src/sim/brains/enemy/melee.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

const originalRandom = Math.random;

// a raider with his turn to strike, `distance` from a hero on the same road
function thinking(kind, { distance, roll }) {
  const game = createPlayingGame();
  const raider = spawnRaiderAt(game, kind, { x: game.player.x + distance, y: game.player.y });
  Object.assign(raider, { hasToken: true, facing: -1 });
  raider.ai.cooldown = 0;
  Math.random = () => roll;
  thinkMelee(game, raider, { distance, playerDown: false });

  return raider.move?.id ?? null;
}

describe('a raider with his turn to strike', () => {
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('strikes a hero in reach with the blow of his type', () => {
    expect(thinking('diver', { distance: 34, roll: 1 })).toBe('fishSpear');
    expect(thinking('poler', { distance: 42, roll: 1 })).toBe('poleJab');
    expect(thinking('oarsman', { distance: 34, roll: 1 })).toBe('oarSweep');
  });

  it('strikes with the second blow of his type now and then, where it has one', () => {
    expect(thinking('stonespear', { distance: 30, roll: 0.37 })).toBe('stoneSweep');
    expect(thinking('stonespear', { distance: 30, roll: 0.39 })).toBe('stoneThrust');
    expect(thinking('diver', { distance: 30, roll: 0 })).toBe('fishSpear');
  });

  it('goes for one just out of reach now and then, as often as his type says', () => {
    expect(thinking('diver', { distance: 60, roll: 0.039 })).toBe('spearRush');
    expect(thinking('poler', { distance: 60, roll: 0.029 })).toBe('poleVault');
    expect(thinking('poler', { distance: 60, roll: 0.039 })).toBe(null);
    expect(thinking('oarsman', { distance: 60, roll: 0.011 })).toBe('oarChop');
    expect(thinking('oarsman', { distance: 60, roll: 0.029 })).toBe(null);
    expect(thinking('jackal', { distance: 60, roll: 0.039 })).toBe('pounce');
    expect(thinking('jackal', { distance: 60, roll: 0.041 })).toBe(null);
  });
});
