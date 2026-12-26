import { describe, expect, it } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import { zoneStartX } from '../../../../dev/tour/src/timeline/road.js';
import { seekTo } from '../../../../dev/tour/src/timeline/seek.js';
import { MISSIONS, missionAt } from '../../../../src/data/missions/index.js';
import { SLAB } from '../../../../src/data/slabs.js';
import { crackSlab, updateSlabs } from '../../../../src/sim/hazards/slabs.js';
import { isRiding, openExit } from '../../../../src/sim/stage/exits.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { floorBelow, groundAt } from '../../../../src/sim/stage/terrain.js';
import { tick } from '../../../../src/sim/tick.js';
import { createScenarioGame } from '../../../support/game-driver.js';
import { ISLAND_ROAD, across, itIsUp, playMove } from '../../../support/false-naga-game.js';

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
  it('finds the slabs of the island where they stood before the drones of the False Naga carried them off', () => {
    const { game, boss } = itIsUp();
    const slabs = () =>
      game.terrain.platforms.filter(({ kind }) => kind === 'npPoolSlab28').map(({ x }) => x);
    const stood = slabs();
    const others = game.terrain.platforms.length - stood.length;
    playMove(game, boss, 'slabsGo', 150);
    expect(slabs()).toEqual([]);

    seekTo(game, missionAt(ISLAND_ROAD), across(20));

    expect(slabs()).toEqual(stood);
    expect(game.terrain.platforms).toHaveLength(others + stood.length);
  });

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

  it('puts back what plays once on the road, wherever the tour had come to with it', () => {
    const mission = MISSIONS.find(({ theme }) => theme === 'bengMealea');
    const game = playing(mission.index);
    const zone = mission.zones.find(({ scene }) => scene === 'passages');
    const goPast = () =>
      Object.assign(game.lures[0], { state: 'gone', x: game.lures[0].out, stop: 2 });

    seekTo(game, mission, zone.right - 200);
    goPast();
    game.lamps.forEach((lamp) => Object.assign(lamp, { lit: 0, out: 9 }));
    game.derricks[0].state = 'hung';
    const [stone] = game.slabs;
    const floorUnder = () => floorBelow(game.terrain, stone.x, stone.y - 8);
    const decks = game.terrain.platforms.length;
    crackSlab(game, stone);
    for (let i = 0; i < SLAB.crack + 40; i++) {
      updateSlabs(game);
    }

    expect(stone.state).toBe('broken');
    expect(floorUnder()).toBeGreaterThan(stone.y);

    const roofs = mission.zones.find(({ scene }) => scene === 'roofs');
    seekTo(game, mission, roofs.left + 200);
    expect(game.lures[0]).toMatchObject({ state: 'unlit', stop: 0, x: game.lures[0].from });
    expect(game.lamps.filter(({ place }) => place !== 'gate').every(({ lit }) => lit === 1)).toBe(
      true,
    );
    expect(game.derricks[0].state).toBe('still');
    expect(game.slabs[0].state).toBe('whole');
    expect(floorUnder()).toBe(stone.y);
    expect(game.terrain.platforms).toHaveLength(decks);
    expect(game.terrain.platforms).toContain(game.slabs[0].deck);
  });

  it('keeps the decks it has, and the ground laid with them, while none of them has gone', () => {
    const mission = MISSIONS.find(({ theme }) => theme === 'bengMealea');
    const game = playing(mission.index);
    const { terrain } = game;
    seekTo(game, mission, 3000);
    seekTo(game, mission, 900);

    expect(game.terrain).toBe(terrain);
    expect(game.terrain.platforms).toContain(game.slabs[0].deck);
  });
});
