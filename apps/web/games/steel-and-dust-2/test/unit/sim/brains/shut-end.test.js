import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { waitsForShot } from '../../../../src/sim/brains/enemy/shut-end.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

const ROAD = MISSIONS.findIndex(({ fairEnds }) => fairEnds);
const OTHER = MISSIONS.findIndex(({ fairEnds }) => !fairEnds);
const END = 900;

function atTheEnd({ short = 10, missionIndex = ROAD } = {}) {
  const game = createPlayingGame();
  Object.assign(game, { missionIndex, gateRun: null, arena: { left: 0, right: END } });
  game.camera.x = END - 384;
  game.player.x = END - 6 - short;
  const [first, second] = [700, 740].map((x) =>
    spawnRaiderAt(game, 'sling', { x, y: game.player.y }),
  );
  game.fighters = [game.player, first, second];
  game.projectiles = [];

  return { game, first, second };
}

describe('a hero with a shut end at his back', () => {
  it('has one shot at a time to look out for', () => {
    const { game, first, second } = atTheEnd();
    expect(waitsForShot(game, second)).toBe(false);

    first.state = 'attack';
    expect(waitsForShot(game, second)).toBe(true);
    expect(waitsForShot(game, first)).toBe(false);

    first.state = 'idle';
    game.projectiles = [{ side: 'enemy' }];
    expect(waitsForShot(game, second)).toBe(true);

    game.projectiles = [{ side: 'player' }];
    expect(waitsForShot(game, second)).toBe(false);
  });

  it.each([
    ['out on the open road', { short: 60 }],
    ['on every other road', { missionIndex: OTHER }],
  ])('is shot at by all of them %s', (_where, how) => {
    const { game, first, second } = atTheEnd(how);
    first.state = 'attack';

    expect(waitsForShot(game, second)).toBe(false);
  });
});
