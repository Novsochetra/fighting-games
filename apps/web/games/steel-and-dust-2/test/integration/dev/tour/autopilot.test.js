import { describe, expect, it } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import { MISSIONS, missionAt } from '../../../../src/data/missions/index.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { tick } from '../../../../src/sim/tick.js';
import { THICKETS, apCourt } from '../../../support/ap-court.js';
import { createScenarioGame } from '../../../support/game-driver.js';
import { stand } from '../../../support/ride-game.js';

const roadOf = (name) => MISSIONS.findIndex(({ theme }) => theme === name);
const NEW_ROADS = ['bengMealea', 'neakPean', 'preahKhan'];
const NEW_MISSIONS = [12, 13, 14, 15, 16, 17, 20, 21, ...NEW_ROADS.map(roadOf)];
const LIMIT = 60 * 60 * 8;
// a whole mission in one test: on a busy machine the longest outlasts the limit the others have
const A_MISSION_TAKES = 90_000;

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
  it.each(NEW_MISSIONS)(
    'walks mission %i to its boss without help',
    (mission) => {
      expect(tourTo(mission, { quickFights: true })).toEqual({ reached: true, stuck: [] });
    },
    A_MISSION_TAKES,
  );

  it.each(NEW_MISSIONS)(
    'fights mission %i through to its boss',
    (mission) => {
      expect(tourTo(mission, { quickFights: false })).toMatchObject({ reached: true });
    },
    A_MISSION_TAKES,
  );

  it('comes at the Ap over the thorns of her court, and leaves them standing', () => {
    const { game, left, leave } = apCourt();
    while (!game.boss?.shown) {
      tick(game);
    }

    const [, thicket] = THICKETS;
    stand(game, game.player, left + thicket - 50);
    game.boss.x = left + thicket + 80;

    const memory = createMemory();
    let furthest = 0;
    for (let i = 0; i < 60; i++) {
      drive(game, memory, { quickFights: false });
      tick(game);
      furthest = Math.max(furthest, game.player.x - left);
    }

    leave();
    expect(furthest).toBeGreaterThan(thicket + 10);
    expect(game.fences.map(({ hits }) => hits)).toEqual([0, 0]);
  });
});
