import { expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { strikeFence } from '../../../src/sim/hazards/fences.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stageClear } from '../../../src/sim/stage/stage-clear.js';
import { placeOnGround } from '../../../src/sim/fighters/terrain-motion.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const BENG_MEALEA = MISSIONS.findIndex(({ theme }) => theme === 'bengMealea');
const court = MISSIONS[BENG_MEALEA].zones.at(-1);
const LONG_ENOUGH = 900;

function clearedAt(offset) {
  const game = createTestGame();
  selectMission(game, BENG_MEALEA);
  startPlay(game);
  game.stage.zoneIndex = MISSIONS[BENG_MEALEA].zones.length - 1;
  game.arena = { left: court.left, right: court.right };
  game.camera.x = court.left;
  game.player.x = court.left + offset;
  placeOnGround(game.terrain, game.player);
  stageClear(game);

  return game;
}

// the Ap's court has two thickets, and hers was the last road when it was made: once a road followed it, a hero who
// had left one standing between him and the gate ran against it for good
it.each([30, 80, 128, 150, 200, 232, 280])(
  'takes the hero over the thorns of the Ap’s court and into the gate, from %i px into it',
  (offset) => {
    const game = clearedAt(offset);
    for (let i = 0; i < LONG_ENOUGH && game.missionIndex === BENG_MEALEA; i++) {
      runTicks(game, 1);
      if (game.gateRun?.phase === 'gone') {
        break;
      }
    }

    expect(game.gateRun?.phase).toBe('gone');
  },
);

it('sends him straight on where the thorns are broken down', () => {
  const game = clearedAt(150);
  for (const fence of game.fences) {
    for (let i = 0; i < 3; i++) {
      fence.cooldown = 0;
      strikeFence(game, fence);
    }
  }

  const jumpedAt = [];
  for (let i = 0; i < LONG_ENOUGH && game.gateRun?.phase !== 'gone'; i++) {
    runTicks(game, 1);
    if (game.player.airborne) {
      jumpedAt.push(game.player.x - court.left);
    }
  }

  expect(game.gateRun?.phase).toBe('gone');
  expect(jumpedAt.filter((x) => x < 240)).toEqual([]);
});
