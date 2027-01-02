import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stageClear } from '../../../src/sim/stage/stage-clear.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find(({ theme }) => theme === 'tonleSap');
const pool = mission.zones.at(-1);

function atTheDock() {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  Object.assign(game, { arena: { left: pool.left, right: pool.right }, fighters: [game.player] });
  Object.assign(game.stage, { zoneIndex: mission.zones.length - 1, spawnQueue: [] });
  Object.assign(game.player, { x: pool.left + 300, y: mission.props.at(-1).y });
  game.camera.x = pool.left;

  return game;
}

function runUntil(game, done) {
  for (let ticks = 0; !done() && ticks < 2000; ticks++) {
    runTicks(game, 1);
  }
}

describe("the door past the Tonle Sap's boss", () => {
  it('stays off his screen while he is fought, behind its right edge', () => {
    const game = atTheDock();
    runTicks(game, 120);

    expect(game.camera.x).toBe(pool.left);
    expect(mission.wayOut.doorway.left).toBeGreaterThan(pool.left + VIEW_WIDTH);
  });

  it('comes into view with the hero who runs out to it, and the next road opens', () => {
    const game = atTheDock();
    stageClear(game);
    runUntil(game, () => game.gateRun?.phase === 'gone');

    expect(game.camera.x).toBeGreaterThan(mission.length - VIEW_WIDTH - 2);
    expect(game.player.x).toBeLessThan(mission.wayOut.doorway.right);

    runUntil(game, () => game.missionIndex === mission.index + 1);
    expect(game.gateRun.doorway).toBe(MISSIONS[mission.index + 1].wayIn);
  });
});
