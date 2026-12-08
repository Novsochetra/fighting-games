import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { stand } from '../../support/ride-game.js';
import { routeGame } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const TA_PROHM = MISSIONS.find((mission) => mission.theme === 'taProhm');
const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function zoneGame(zoneIndex) {
  const { game, zone } = routeGame('taProhm', zoneIndex);
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = null;

  return { game, zone };
}

// the queue a wave goes into the moment the hero walks up to it, the zone's field clear
function releasedQueue(from) {
  const zoneIndex = TA_PROHM.zones.findIndex((zone) =>
    zone.waves.some((wave) => wave.from === from),
  );
  const { game, zone } = zoneGame(zoneIndex);
  const waveIndex = zone.waves.findIndex((wave) => wave.from === from);
  game.arena = { left: zone.left, right: zone.right };
  Object.assign(game.stage, { waveIndex: waveIndex - 1, waveDelay: 0, spawnQueue: [] });
  stand(game, game.player, zone.waves[waveIndex].at + 4);
  game.camera.x = game.player.x - 160;

  for (let tick = 0; tick < 120 && game.stage.waveIndex < waveIndex; tick++) {
    runTicks(game, 1);
  }

  return { wave: zone.waves[waveIndex], queue: game.stage.spawnQueue };
}

describe('the waves of a zone', () => {
  it('holds back a first wave placed further in until the hero walks up to it', () => {
    const zoneIndex = TA_PROHM.zones.findIndex((zone) => zone.waves[0].at > zone.at);
    const { game, zone } = zoneGame(zoneIndex);
    stand(game, game.player, zone.at + 10);

    runTicks(game, 120);

    expect(game.arena).toEqual({ left: zone.left, right: zone.right });
    expect(game.stage.waveIndex).toBe(-1);
    expect(game.stage.spawnQueue).toEqual([]);
    expect(raiders(game)).toEqual([]);

    stand(game, game.player, zone.waves[0].at + 4);
    runTicks(game, 120);

    expect(game.stage.waveIndex).toBe(0);
    expect(raiders(game).length + game.stage.spawnQueue.length).toBe(zone.waves[0].kinds.length);
  });

  it('sends every raider of a wave in from its one side when it names one', () => {
    for (const [from, side] of [
      ['right', 1],
      ['left', -1],
    ]) {
      const { wave, queue } = releasedQueue(from);

      expect(
        queue.map((raider) => raider.kind),
        from,
      ).toEqual(wave.kinds);
      expect(
        queue.every((raider) => raider.side === side),
        from,
      ).toBe(true);
    }
  });
});
