import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const fought = mission.zones.filter((zone) => zone.waves.length > 0 && !zone.boss && !zone.lake);
// every screen a wave can be fought on in a zone, the last of them against its right end
const screensOf = ({ left, right }) => {
  const screens = [];
  for (let x = left; x < right - VIEW_WIDTH; x += 64) {
    screens.push(x);
  }

  return [...screens, Math.max(left, right - VIEW_WIDTH)];
};

function onScreen(index, camera) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;
  Object.assign(game.stage, { zoneIndex: index, waveIndex: 0, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.camera.x = camera;
  game.arena = { left: camera, right: camera + VIEW_WIDTH };
  Object.assign(game.player, { x: camera + 120, invincible: 9999 });

  return game;
}

// who walks in from a side, and the highest he stands as he comes: long enough to climb whatever
// is in his way
function highest(index, camera, side) {
  const game = onScreen(index, camera);
  spawnEnemy(game, 'knife', side);
  const raider = game.fighters.at(-1);
  let top = raider.y;
  for (let i = 0; i < 200; i++) {
    runTicks(game, 1);
    top = Math.min(top, raider.y);
  }

  return top;
}

describe('Banteay Chhmar, raiders walking in', () => {
  it.each(fought.map((zone) => [zone.label, zone]))(
    'never stand above the top of the screen in %s',
    (_, zone) => {
      const index = mission.zones.indexOf(zone);
      const high = screensOf(zone).flatMap((camera) =>
        [-1, 1]
          .map((side) => ({ camera: camera - zone.left, side, y: highest(index, camera, side) }))
          .filter(({ y }) => y < 0),
      );

      expect(high).toEqual([]);
    },
  );
});
