import { describe, expect, it } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import { zoneStartX } from '../../../../dev/tour/src/timeline/road.js';
import { seekTo } from '../../../../dev/tour/src/timeline/seek.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { isRiding, openExit } from '../../../../src/sim/stage/exits.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../../src/sim/stage/terrain.js';
import { tick } from '../../../../src/sim/tick.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const KOH_KER = 16;
const TA_PROHM = 14;
const LIFT = 1;
const UPPER_TIERS = 3;

function playing(mission) {
  const game = createScenarioGame('moss', mission);
  startPlay(game);

  return game;
}

describe('a seek on the tour timeline', () => {
  it('sets the hero down on the road, in the zone there, with the camera on him', () => {
    const game = playing(KOH_KER);
    const mission = missionAt(KOH_KER);
    const x = seekTo(game, mission, 4900);

    expect(game.player.x).toBe(4900);
    expect(x).toBe(4900);
    expect(mission.zones[game.stage.zoneIndex].label).toBe('Upper Tiers');
    expect(game.camera.x).toBeLessThanOrEqual(4900);
    expect(game.camera.x + 384).toBeGreaterThan(4900);
    expect(game.player.airborne).toBe(false);
  });

  it('lets the game and the autopilot play on from there to the boss', () => {
    const game = playing(KOH_KER);
    const mission = missionAt(KOH_KER);
    seekTo(game, mission, 4700);
    const memory = createMemory();
    let ticks = 0;

    while (game.stage.zoneIndex < mission.zones.length - 1 && ticks < 60 * 60 * 3) {
      keepAlive(game);
      drive(game, memory, { quickFights: true });
      tick(game);
      ticks++;
    }

    expect(mission.zones[game.stage.zoneIndex].label).toBe('The Summit');
  });

  it('stands a hero caught in mid-air on his feet, so he boards the lift he is set down on', () => {
    const game = playing(TA_PROHM);
    const mission = missionAt(TA_PROHM);
    const zone = mission.zones[LIFT];
    Object.assign(game.player, { state: 'air', airborne: true, vy: -4 });
    seekTo(game, mission, zone.exit.x + zone.exit.width / 2);
    game.camera.x = zone.exit.fromCameraX;
    openExit(game, zone);
    tick(game);

    expect(isRiding(game)).toBe(true);
  });

  it('stands him on the deck a lift lands on over open air, not on the ground far below', () => {
    const game = playing(KOH_KER);
    const mission = missionAt(KOH_KER);
    const x = seekTo(game, mission, zoneStartX(mission, UPPER_TIERS));
    const pedestal = game.terrain.platforms.find((deck) => x > deck.x && x < deck.x + deck.width);

    expect(game.player.y).toBe(pedestal.y);
    expect(pedestal.y).toBeLessThan(groundAt(game.terrain, x));
  });

  it('leaves a boss who had come behind, his health bar with him', () => {
    const game = playing(KOH_KER);
    const mission = missionAt(KOH_KER);
    seekTo(game, mission, mission.length - 200);
    spawnEnemy(game, mission.zones.at(-1).waves[0].kinds[0], 1);
    expect(game.boss).not.toBeNull();

    seekTo(game, mission, 900);
    tick(game);

    expect(game.boss).toBeNull();
  });

  it('goes back down the road too, after the zones ahead were played', () => {
    const game = playing(KOH_KER);
    const mission = missionAt(KOH_KER);
    seekTo(game, mission, 5000);
    seekTo(game, mission, 900);

    expect(mission.zones[game.stage.zoneIndex].label).toBe('Jungle Road');
    expect(game.stage.roadFrom).toBe(0);
  });
});
