import { afterEach, describe, expect, it } from 'vitest';
import { MISSIONS, missionAt } from '../../../src/data/missions/index.js';
import {
  firstMission,
  isLastMission,
  isOnRoad,
  missionAtPlace,
  missionCount,
  missionPlace,
  nextMission,
  openReleasedRoad,
  openWholeRoad,
  RELEASED,
} from '../../../src/data/missions/road.js';

const released = RELEASED.map((theme) => MISSIONS.findIndex((mission) => mission.theme === theme));

afterEach(openWholeRoad);

describe('the whole road', () => {
  it('runs through every mission in the order they are written', () => {
    expect(firstMission()).toBe(0);
    expect(nextMission(0)).toBe(1);
    expect(missionCount()).toBe(MISSIONS.length);
    expect(isLastMission(MISSIONS.length - 1)).toBe(true);
    expect(nextMission(MISSIONS.length - 1)).toBeUndefined();
    expect(MISSIONS.every((mission, i) => missionPlace(i) === mission.number)).toBe(true);
  });
});

describe('the released road', () => {
  it('names missions the game has, each once', () => {
    expect(RELEASED.length).toBeGreaterThan(0);
    expect(released).not.toContain(-1);
    expect(new Set(released).size).toBe(RELEASED.length);
  });

  it('runs through the released missions alone, numbered from one', () => {
    openReleasedRoad();

    expect(firstMission()).toBe(released[0]);
    expect(missionCount()).toBe(released.length);
    expect(released.map(missionPlace)).toEqual(released.map((_, i) => i + 1));
    expect(released.map(nextMission)).toEqual([...released.slice(1), undefined]);
    expect(isLastMission(released.at(-1))).toBe(true);
    expect(missionAtPlace(1)).toBe(missionAt(released[0]));
    expect(MISSIONS.filter(({ index }) => isOnRoad(index))).toHaveLength(released.length);
  });
});
