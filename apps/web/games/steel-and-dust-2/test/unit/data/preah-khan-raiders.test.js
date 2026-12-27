import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import {
  missionEnemyKinds,
  missionEnemySheets,
} from '../../../src/data/missions/mission-enemies.js';

const ROAD = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');

const wornElsewhere = new Set(
  MISSIONS.flatMap((_, index) => (index === ROAD ? [] : [...missionEnemySheets(index)])),
);

describe('the raiders of Preah Khan', () => {
  // three of them once wore sheets a script had drawn for this road alone
  it('each wear a sheet that the raiders of another mission wear too', () => {
    const raiders = [...missionEnemyKinds(ROAD)].filter((kind) => !ENEMY_TYPES[kind].boss);
    const own = raiders.filter((kind) => !wornElsewhere.has(ENEMY_TYPES[kind].sprite));

    expect(raiders.length).toBeGreaterThan(5);
    expect(own).toEqual([]);
  });
});
