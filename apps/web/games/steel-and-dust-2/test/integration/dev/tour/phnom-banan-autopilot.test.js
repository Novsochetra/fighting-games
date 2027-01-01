import { describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { tick } from '../../../../src/sim/tick.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const LIMIT = 60 * 60 * 10;
// some minutes of play, slow on a busy computer
const PATIENCE = 120000;

const atBoss = (game) => game.stage.zoneIndex === mission.zones.length - 1;
const isOver = (game) => game.mode === 'clear' || game.missionIndex !== mission.index;

// the autopilot plays the road from its way in, with nobody at the keys
function tour({ quickFights, until }) {
  const game = createScenarioGame('moss', mission.index);
  startPlay(game);
  const memory = createMemory();
  const stuck = [];

  for (let i = 0; !until(game) && i < LIMIT; i++) {
    keepAlive(game);
    const stuckAt = drive(game, memory, { quickFights });
    if (stuckAt !== null) {
      stuck.push(Math.round(stuckAt));
    }

    tick(game);
  }

  return { arrived: until(game), stuck };
}

describe('the tour of Phnom Banan', () => {
  it(
    'walks to its boss without help, down one ride and up the other',
    () => {
      expect(tour({ quickFights: true, until: atBoss })).toEqual({ arrived: true, stuck: [] });
    },
    PATIENCE,
  );

  it(
    'fights through every wave, and its boss, to the end of the road',
    () => {
      expect(tour({ quickFights: false, until: isOver })).toMatchObject({ arrived: true });
    },
    PATIENCE,
  );
});
