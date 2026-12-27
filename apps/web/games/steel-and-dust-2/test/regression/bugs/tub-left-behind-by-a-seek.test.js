import { describe, expect, it } from 'vitest';
import { seekTo } from '../../../dev/tour/src/timeline/seek.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { createScenarioGame } from '../../support/game-driver.js';

const ROAD = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const MOAT = 4;

// the timeline moved the moat's raft under the hero and left the raiders' tub that stands on it hanging over the water
describe('a seek over the moat', () => {
  it('takes what stands on the raft along with it, there and back', () => {
    const game = createScenarioGame('moss', ROAD);
    startPlay(game);
    const mission = MISSIONS[ROAD];
    const { left } = mission.zones[MOAT];
    const raft = game.boats.find(({ kind }) => kind === 'ropeRaft');
    const placeOfTub = () => game.breakables.find(({ aboard }) => aboard).x - raft.x;
    const place = placeOfTub();

    for (const offset of [240, 380, 470, 300, -100]) {
      seekTo(game, mission, left + offset);
      expect([offset, placeOfTub()]).toEqual([offset, place]);
    }

    expect(place).toBeGreaterThan(0);
    expect(place).toBeLessThan(raft.width);
  });
});
