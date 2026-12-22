import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOAT, BOAT_KINDS } from '../../../src/data/boats.js';
import { RAFT, ferryGame } from '../../support/sambor-ferry.js';
import { SAMBOR } from '../../support/sambor-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const FAR_BANK = SAMBOR.zones[RAFT].left + 952;
const originalRandom = Math.random;

// the last raider has fallen: the road has gone on to the causeway
function wonFerry(shift = 200) {
  const game = ferryGame();
  Object.assign(game.stage, { zoneIndex: RAFT + 1 });
  game.arena = null;
  for (const raft of game.boats) {
    Object.assign(raft, { x: raft.x + shift, sailing: true });
  }

  game.player.x += shift;
  // no hero is let out past the edges of the screen
  game.camera.x = SAMBOR.zones[RAFT].left + shift;

  return game;
}

// px a tick over the next `ticks`
function paceOver(game, ticks) {
  const from = game.boats[0].x;
  runTicks(game, ticks);

  return (game.boats[0].x - from) / ticks;
}

describe('how fast the ferry over the old moat is hauled', () => {
  beforeEach(() => {
    Math.random = seededRandom(13);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is hauled faster until its first raiders are out, so its first seconds are not empty', () => {
    const game = ferryGame();
    let ticks = 0;
    while (game.stage.waveIndex < 0 && ticks < 600) {
      runTicks(game, 1);
      ticks++;
    }

    expect(ticks).toBeLessThan(3.5 * 60);
  });

  it('falls back to its own pace for the fight', () => {
    const game = ferryGame();
    game.arena = { left: SAMBOR.zones[RAFT].left, right: SAMBOR.zones[RAFT].right };
    game.stage.waveIndex = 0;

    expect(paceOver(game, 60)).toBeLessThan(BOAT.speed * (1 + BOAT.surge));
  });

  it('is pulled home once the last raider is beaten, slowing as it comes in', () => {
    const game = wonFerry();
    const { hauled } = BOAT_KINDS.spBrickRaft;
    runTicks(game, 60);

    expect(paceOver(game, 30)).toBeGreaterThan(BOAT.speed * hauled * 0.8);

    const [raft] = game.boats;
    while (raft.mooring - raft.x > 8) {
      runTicks(game, 1);
    }

    expect(paceOver(game, 4)).toBeLessThan(BOAT.speed * 1.5);
  });

  it('lets nobody down who jumps while it is pulled', () => {
    const game = wonFerry();
    runTicks(game, 60);
    const [raft] = game.boats;
    const along = game.player.x - raft.x;
    Object.assign(game.player, { airborne: true, vy: -6, state: 'jump' });
    while (game.player.airborne) {
      runTicks(game, 1);
    }

    expect(game.player.y).toBe(raft.y);
    expect(Math.abs(game.player.x - raft.x - along)).toBeLessThan(40);
  });

  it('lands whoever steps off its front in the shallows on the bank, unhurt', () => {
    const game = wonFerry(560);
    Object.assign(game.player, { x: FAR_BANK - 50, y: 184, airborne: true, vy: 2 });
    const { hp } = game.player;
    runTicks(game, 30);

    expect(game.player.hp).toBe(hp);
    expect(game.player.x).toBeGreaterThanOrEqual(FAR_BANK);
  });

  it('still costs a hero who falls in further out, back on the nearest raft', () => {
    const game = wonFerry(480);
    Object.assign(game.player, { x: FAR_BANK - 100, y: 184, airborne: true, vy: 2 });
    const { hp } = game.player;
    runTicks(game, 30);

    expect(game.player.hp).toBeLessThan(hp);
    expect(game.player.x).toBeLessThan(FAR_BANK);
  });
});
