import { beforeEach, describe, expect, it } from 'vitest';
import { launchRaiderBoat } from '../../../../src/sim/hazards/raider-boat-launch.js';
import { createGallopGame, raidersIn } from '../../../support/gallop-game.js';
import { runTicks } from '../../../support/test-game.js';

let game;
let raft;

beforeEach(() => {
  game = createGallopGame();
  [raft] = game.boats;
  raft.x += 500;
  raft.roofs[0].x += 500;
  Object.assign(game.player, { x: raft.x + 90, y: raft.y });
  game.stage.zoneIndex = game.gallop.index;
  game.camera.x = raft.x - 76;
  launchRaiderBoat(game, { kind: 'sling', side: 1 });
});

describe('the slinger of a crew alongside', () => {
  it('leaps up onto the thatch and holds it for a while', () => {
    const [sling] = raidersIn(game);
    const [roof] = raft.roofs;
    let held = 0;
    let first = null;
    for (let i = 0; i < 900 && !sling.removed; i++) {
      game.player.hp = game.player.maxHp;
      runTicks(game, 1);
      const onThatch = !sling.airborne && sling.y === roof.y;
      if (!first && !sling.airborne && sling.boards?.leapt) {
        first = onThatch ? 'thatch' : 'deck';
      }

      held += onThatch ? 1 : 0;
    }

    expect(first).toBe('thatch');
    expect(held).toBeGreaterThan(200);
  });
});
