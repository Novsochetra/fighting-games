import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { followFloor } from '../../../src/sim/fighters/terrain-motion.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stageClear } from '../../../src/sim/stage/stage-clear.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

// Bug: with Bokor's roof cleared and the hero behind the chimney's raised base (zone x 96–128,
// steps of 16 and 32), the run for the door pressed him against its face: he ran on the spot under
// the steps and never reached the doorway, so the clear never moved on to the next road
const BOKOR = MISSIONS.find((mission) => mission.theme === 'bokor');
const roof = BOKOR.zones.at(-1);

function clearedBehindTheDeck(offset) {
  const game = createTestGame();
  selectMission(game, BOKOR.index);
  startPlay(game);

  Object.assign(game, { arena: { left: roof.left, right: roof.right } });
  game.stage.zoneIndex = BOKOR.zones.length - 1;
  game.camera.x = roof.left;
  game.player.x = roof.left + offset;
  followFloor(game.terrain, game.player);

  stageClear(game);

  return game;
}

describe("the hero's way out of Bokor's roof", () => {
  it.each([20, 60, 88])('reaches the doorway from behind the raised deck (zone x %i)', (offset) => {
    const game = clearedBehindTheDeck(offset);

    let ticks = 0;
    while (game.gateRun?.phase !== 'gone' && ticks < 1500) {
      runTicks(game, 1);
      ticks++;
    }

    expect(game.gateRun?.phase).toBe('gone');
    expect(game.player.x).toBeGreaterThan(BOKOR.wayOut.doorway.left);
  });
});
