import { describe, expect, it } from 'vitest';
import { layoutMission } from '../../../src/data/missions/layout.js';

const missionWith = (zone, boss = {}) =>
  layoutMission(
    {
      name: 'Test Road',
      theme: 'pineRidge',
      boss: 'khan',
      reinforcements: ['grunt'],
      crates: [],
      endWall: 'tpDoor',
      zones: [
        { screens: 1, waves: [['grunt']], ...zone },
        { boss: 'khan', label: 'Camp', ...boss },
      ],
    },
    4,
  );

describe('what a zone may say of itself', () => {
  it('keeps the boat its raiders come in, one or two', () => {
    expect(missionWith({ raiderBoat: 'ferry' }).zones[0].raiderBoat).toBe('ferry');
    expect(missionWith({ raiderBoat: ['ferry', 'longboat'] }).zones[0].raiderBoat).toEqual([
      'ferry',
      'longboat',
    ]);
    expect(missionWith({}).zones[0]).not.toHaveProperty('raiderBoat');
  });

  it("keeps how much of its ends a boss's storm covers", () => {
    const [, camp] = missionWith({}, { storm: { left: 64, right: 84 } }).zones;

    expect(camp.storm).toEqual({ left: 64, right: 84 });
  });

  it('places what its boss goes back to from its own left wall', () => {
    const [, camp] = missionWith({}, { pedestal: { at: 300 } }).zones;

    expect(camp.pedestal.x).toBe(camp.left + 300);
  });

  it('lets its boss sleep on before he is met, only where he waits on his ground', () => {
    const waveOf = (boss) => missionWith({}, boss).zones[1].waves[0];

    expect(waveOf({ bossWaitsAt: 200, bossWakes: 90 })).toMatchObject({ wakes: 90 });
    expect(waveOf({ bossWaitsAt: 200 })).not.toHaveProperty('wakes');
    expect(waveOf({ bossWakes: 90 })).not.toHaveProperty('wakes');
  });

  it('lets its boss be met after waves of its own, on a screen further on', () => {
    const waves = [{ kinds: ['grunt'], at: 200, lock: true }];
    const boss = { waves, screens: 3, bossWaitsAt: 700, bossMetFrom: 0, bossLocksAt: 500 };
    const [, camp] = missionWith({}, boss).zones;

    expect(camp.waves.map(({ kinds }) => kinds)).toEqual([['grunt'], ['khan']]);
    expect(camp.waves[1]).toMatchObject({
      at: camp.left,
      lockAt: camp.left + 500,
      waitsAt: camp.left + 700,
      lock: true,
    });
  });

  it("says where its scenery takes over from the last zone's, and that its road goes on", () => {
    const [, camp] = missionWith({}, { sceneFrom: -40, roadGoesOn: true }).zones;

    expect(camp).toMatchObject({ sceneFrom: camp.left - 40, roadGoesOn: true });
    expect(missionWith({}).zones[1]).not.toHaveProperty('sceneFrom');
  });
});
