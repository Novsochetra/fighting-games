import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { screenEdges } from '../../../../src/sim/fighters/arena-bounds.js';
import { selectMission, startPlay } from '../../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { buildTerrain, useTerrain } from '../../../support/terrain-game.js';
import { createTestGame } from '../../../support/test-game.js';

// a wall that stands over the screen's top, just outside the screen's left edge
const WALLED = buildTerrain({
  ground: [
    [0, 0],
    [380, 0],
    [380, 200],
    [396, 200],
    [396, 0],
  ],
});
const NEAK_PEAN = MISSIONS.findIndex((mission) => mission.theme === 'neakPean');

function walkInFromLeft(mission) {
  const game = createTestGame();
  selectMission(game, mission);
  startPlay(game);
  useTerrain(game, WALLED);
  game.camera.x = 400;

  spawnEnemy(game, 'knife', -1);

  return { raider: game.fighters.at(-1), edges: screenEdges(game) };
}

describe('a raider due in over a wall that stands off the screen', () => {
  it('comes in from the other side on a road that asks it', () => {
    const { raider, edges } = walkInFromLeft(NEAK_PEAN);

    expect(raider.x).toBeGreaterThan(edges.right);
    expect(raider.facing).toBe(-1);
  });

  it('walks in from his own side on every road that does not ask', () => {
    const asked = MISSIONS.filter((mission) => mission.noEntryOverWalls);
    const { raider, edges } = walkInFromLeft(0);

    expect(asked.map((mission) => mission.theme)).toEqual([
      'neakPean',
      'banteayChhmar',
      'phnomBanan',
      'banteaySreiDawn',
    ]);
    expect(raider.x).toBeLessThan(edges.left);
  });
});
