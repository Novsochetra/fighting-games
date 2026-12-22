import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

// Bug: the zone ahead began with the wave count of the zone just cleared (a stale `waveIndex`), so
// its hidden raiders took their cue and leapt from cover before the hero had walked into it, on a
// road walked on and after a ride set him down alike (Koh Rong)
const KOH_RONG = MISSIONS.find((mission) => mission.theme === 'kohRong');

function zoneCleared(mission, index) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');

  game.covers
    .filter((cover) => cover.claim?.zone === index)
    .forEach((cover) => Object.assign(cover, { hider: null, claim: null }));

  game.arena = { left: zone.right - 384, right: zone.right };
  game.camera.x = zone.right - 384;
  stand(game, game.player, zone.right - 60);

  return game;
}

const hiddenIn = (game, zone) =>
  game.covers.filter((cover) => cover.hider && cover.claim?.zone === zone).length;

describe('the hidden raiders of the zone ahead', () => {
  it('stay hidden while the hero has not walked into it yet', () => {
    const game = zoneCleared(KOH_RONG, 0);
    const waiting = hiddenIn(game, 1);

    runTicks(game, 400);

    expect(game.stage.zoneIndex).toBe(1);
    expect(waiting).toBeGreaterThan(0);
    expect(hiddenIn(game, 1)).toBe(waiting);
  });

  it('stay hidden after a ride sets the hero down, until he walks in', () => {
    const game = zoneCleared(KOH_RONG, 2);
    const zone = KOH_RONG.zones[2];
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);
    const waiting = hiddenIn(game, 3);

    runTicks(game, zone.exit.brace + zone.exit.ride + 300);

    expect(game.stage.zoneIndex).toBe(3);
    expect(hiddenIn(game, 3)).toBe(waiting);
  });
});
