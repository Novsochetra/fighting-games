import { describe, expect, it } from 'vitest';
import { canBeStunned } from '../../../src/sim/bosses/khla.js';
import { createPlayingGame } from '../../support/test-game.js';

const REACH = 150;

function heroAndTiger(hero = {}) {
  const game = createPlayingGame();
  Object.assign(game.player, { x: 100, state: 'idle', airborne: false, invincible: 0, ...hero });

  return { tiger: { x: 200 }, hero: game.player };
}

describe("the Kulen Tiger's roar", () => {
  it('stuns a hero standing on the ground in its reach', () => {
    const { tiger, hero } = heroAndTiger();
    expect(canBeStunned(tiger, hero, REACH)).toBe(true);
  });

  it('leaves a hero in the air, out of reach, still invincible or knocked down alone', () => {
    const cases = [
      { airborne: true },
      { x: 20 },
      { invincible: 30 },
      { state: 'down' },
      { state: 'juggle' },
    ];
    for (const hero of cases) {
      const scene = heroAndTiger(hero);
      expect(canBeStunned(scene.tiger, scene.hero, REACH), JSON.stringify(hero)).toBe(false);
    }
  });
});
