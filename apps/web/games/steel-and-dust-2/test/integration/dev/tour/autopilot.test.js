import { describe, expect, it } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { tick } from '../../../../src/sim/tick.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const NEW_MISSIONS = [12, 13, 14, 15, 16, 17, 20, 21];
const LIMIT = 60 * 60 * 8;

// the autopilot plays a mission from its way in until the boss's zone, with nobody at the keys
function tourTo(mission, { quickFights }) {
  const game = createScenarioGame('moss', mission);
  startPlay(game);
  const memory = createMemory();
  const bossZone = missionAt(mission).zones.length - 1;
  const stuck = [];
  let ticks = 0;

  while (game.stage.zoneIndex < bossZone && ticks < LIMIT) {
    keepAlive(game);
    const stuckAt = drive(game, memory, { quickFights });
    if (stuckAt !== null) {
      stuck.push(Math.round(stuckAt));
    }

    tick(game);
    ticks++;
  }

  return { reached: game.stage.zoneIndex === bossZone, stuck };
}

describe('the tour autopilot', () => {
  it.each(NEW_MISSIONS)('walks mission %i to its boss without help', (mission) => {
    expect(tourTo(mission, { quickFights: true })).toEqual({ reached: true, stuck: [] });
  });

  it.each(NEW_MISSIONS)('fights mission %i through to its boss', (mission) => {
    expect(tourTo(mission, { quickFights: false })).toMatchObject({ reached: true });
  });
});
