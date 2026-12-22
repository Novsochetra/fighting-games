import { describe, expect, it } from 'vitest';
import { stand } from '../../support/ride-game.js';
import { clearedZone, zoneOf } from '../../support/sambor-route.js';
import { runTicks } from '../../support/test-game.js';

const FOREST = zoneOf('forest');
const HOD_WAVE = 3;

// how long after the wave's first raider each kind of the rest walks in, for a hero who waits for it
function entrances() {
  const { game, zone } = clearedZone(FOREST);
  game.arena = { left: zone.left, right: zone.right };
  game.fighters = [game.player];
  Object.assign(game.stage, { waveIndex: HOD_WAVE - 1, waveDelay: 0 });
  stand(game, game.player, zone.waves[HOD_WAVE].at + 4);
  game.camera.x = game.player.x - 192;

  const seen = {};
  let first = null;
  for (let i = 0; i < 400; i++) {
    runTicks(game, 1);
    game.player.hp = game.player.maxHp;
    if (game.stage.waveIndex === HOD_WAVE && game.stage.spawnQueue.length === 3) {
      first ??= i;
    }

    game.fighters.slice(1).forEach(({ kind }) => (seen[kind] ??= i - first));
  }

  return seen;
}

describe("the forest's last wave, where the bricks are learned", () => {
  it('keeps its Brick Hod back until the raider before him has been met', () => {
    const { hodman, shield } = entrances();

    expect(hodman).toBeGreaterThanOrEqual(60);
    expect(shield).toBeGreaterThan(hodman);
  });
});
