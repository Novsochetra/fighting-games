import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { createCovers, hideBehind, updateCovers } from '../../../src/sim/hazards/covers.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const TELL = { sprite: 'hook', period: 120, burst: 'leaves' };

function coverGame(heroX) {
  const game = createPlayingGame();
  game.arena = { left: 0, right: 384 * 3 };
  game.stage.waveIndex = 0;
  game.player.x = heroX;
  game.covers = createCovers([{ x: 300, y: 184, halfWidth: 20, height: 40 }]);

  return { game };
}

const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateCovers(game);
  }
}

describe('a raider whose sign is over his cover', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('waits till the zone’s name is off the screen, where his sign says so', () => {
    const { game } = coverGame(290);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: { ...TELL, afterName: true } });
    game.banner = { text: 'The Fallen Galleries' };
    run(game, HIDE.ready * 2);
    expect(raiders(game)).toEqual([]);

    game.banner = null;
    run(game, HIDE.ready);
    expect(raiders(game)).toHaveLength(1);
  });

  it('leaps from under his own sign, where that is what he carries', () => {
    const { game } = coverGame(290);
    Object.assign(game.covers[0], { tuft: [-15, -6] });
    hideBehind(game, { kind: 'assassin', cover: 300, tell: { ...TELL, peeks: true } });
    run(game, HIDE.ready);

    expect(raiders(game)[0].x).toBe(285);
  });
});
