import { describe, expect, it } from 'vitest';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';

const ROOF = 64;

// raiders asked only whether the first player stood on their level, so with one hero on the bridge and
// one in the stream bed under it, nobody ever struck the second
describe('two heroes, one on the road over the other', () => {
  it('are both fought', () => {
    const { game, zone } = openZone(zoneOf('road'), { partner: 'ember' });
    tick(game);
    const { player, partner } = game;
    game.fighters = [player, partner];
    game.arena = { left: zone.left, right: zone.right };
    game.stage.waveIndex = 0;
    game.camera.x = zone.left + 300;
    const x = zone.left + 450;
    stand(game, player, x);
    player.y = 184 - ROOF;
    stand(game, partner, x);
    spawnRaiderAt(game, 'grunt', { x: x + 60, y: groundAt(game.terrain, x + 60) });

    let blows = 0;
    for (let i = 0; i < 1200; i++) {
      tick(game);
      blows += partner.hp < partner.maxHp ? 1 : 0;
      Object.assign(player, { hp: player.maxHp });
      Object.assign(partner, { hp: partner.maxHp });
    }

    expect(blows).toBeGreaterThan(0);
  });
});
