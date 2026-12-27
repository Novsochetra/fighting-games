import { describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../dev/tour/src/autopilot/drive.js';
import { seekTo } from '../../../dev/tour/src/timeline/seek.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { tick } from '../../../src/sim/tick.js';
import { createScenarioGame } from '../../support/game-driver.js';

const ROAD = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const [GATE] = MISSIONS[ROAD].fences.filter(({ look }) => look === 'gate');
const FIVE_SECONDS = 300;

function climbsFrom(before) {
  const game = createScenarioGame('moss', ROAD);
  startPlay(game);
  seekTo(game, MISSIONS[ROAD], GATE.x - before);
  const memory = createMemory();
  let stuck = false;

  for (let i = 0; i < FIVE_SECONDS && game.player.x < GATE.x + 20; i++) {
    keepAlive(game);
    game.fighters = game.fighters.filter(({ side }) => side !== 'enemy');
    game.stage.spawnQueue = [];
    stuck ||= drive(game, memory, { quickFights: true }) !== null;
    tick(game);
  }

  return !stuck && game.player.x >= GATE.x + 20;
}

// the tour struck at the gate on the terrace from the foot of the stair, under it, and never climbed
describe('the tour under the gate of the royal road', () => {
  it('climbs to the gate and breaks it, wherever he comes to the stair from', () => {
    const starts = Array.from({ length: 20 }, (_, i) => 14 + i * 5);

    expect(starts.filter((before) => !climbsFrom(before))).toEqual([]);
  });
});
