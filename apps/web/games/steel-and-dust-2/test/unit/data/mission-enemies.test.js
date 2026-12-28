import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import {
  missionEnemyKinds,
  missionEnemySheets,
} from '../../../src/data/missions/mission-enemies.js';

const FIREFLY_HOLLOW = 5;

describe('the enemies a mission can call onto its road', () => {
  it('are its waves, its mid-bosses and boss, its reinforcements and the pack a boss howls in', () => {
    const kinds = missionEnemyKinds(FIREFLY_HOLLOW);
    expect(kinds).toContain('gnoll');
    expect(kinds).toContain('khan');
    for (const kind of MISSIONS[FIREFLY_HOLLOW].reinforcements) {
      expect(kinds).toContain(kind);
    }

    expect(kinds).toContain('hound');
  });

  it('are also the raiders who stand about from the start, and the twin of a boss of two bodies', () => {
    const index = MISSIONS.findIndex(({ theme }) => theme === 'samborPreiKuk');
    const waves = MISSIONS[index].zones.flatMap((zone) => zone.waves);
    const standing = waves.flatMap((wave) => wave.standing ?? []).map(({ kind }) => kind);
    const kinds = [...missionEnemyKinds(index)];

    expect(standing.length).toBeGreaterThan(0);
    expect(kinds).toEqual(expect.arrayContaining([...standing, 'singha', 'singhaMoss']));
  });

  it('are also the soldiers carved in its walls, whom no wave has to name', () => {
    const mission = MISSIONS[FIREFLY_HOLLOW];
    const { wallPlaces } = mission;
    expect(missionEnemyKinds(FIREFLY_HOLLOW)).not.toContain('stonedrum');

    mission.wallPlaces = [{ kind: 'stonedrum', x: 100, y: 178, facing: 1, zone: 0 }];
    const kinds = missionEnemyKinds(FIREFLY_HOLLOW);
    mission.wallPlaces = wallPlaces;

    expect(kinds).toContain('stonedrum');
  });

  it('are known enemies, each drawn from a sheet', () => {
    MISSIONS.forEach((mission, index) => {
      for (const kind of missionEnemyKinds(index)) {
        expect(ENEMY_SPRITES[ENEMY_TYPES[kind]?.sprite], `${mission.name} ${kind}`).toBeDefined();
      }

      expect(missionEnemySheets(index), mission.name).toContain(ENEMY_TYPES[mission.boss].sprite);
    });
  });
});

describe('the sheets Neak Pean loads before it is played', () => {
  const index = MISSIONS.findIndex((mission) => mission.theme === 'neakPean');

  it('are also those of the leaps aboard the hoist', () => {
    expect(missionEnemySheets(index)).toContain('boarders');
    expect(missionEnemySheets(index - 1)).not.toContain('boarders');
  });
});

describe('the raiders who come aboard a ride', () => {
  const aboard = (mission) => mission.zones.flatMap(({ exit }) => exit?.fights ?? []);

  it('are among the enemies of its mission', () => {
    const index = MISSIONS.findIndex((mission) => aboard(mission).length > 0);
    const kinds = aboard(MISSIONS[index]).flatMap((fight) => fight.kinds);

    expect([...missionEnemyKinds(index)]).toEqual(expect.arrayContaining(kinds));
  });
});
