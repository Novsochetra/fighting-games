import { afterEach, describe, expect, it } from 'vitest';
import { BAT_STREAM } from '../../../src/data/bat-stream.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { callBatStream } from '../../../src/sim/hazards/bat-stream.js';
import { updateStreamHazards } from '../../../src/sim/hazards/stream-hazards.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';
import { putOnBatRoad, standAt } from '../../support/bat-road.js';

const MISSION_COUNT = MISSIONS.length;

// a game with the stream at its height over the hero, who stands `offset` px into the zone
function streamAt(offset, change) {
  const { game } = createLootGame();
  const { left } = putOnBatRoad(game, change);
  standAt(game, game.player, left + offset);
  callBatStream(game, { lasts: 2000 });
  wait(game, BAT_STREAM.warn);
  standAt(game, game.player, left + offset);
  wait(game, BAT_STREAM.pushRise);
  standAt(game, game.player, left + offset);

  return { game, left };
}

function wait(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateStreamHazards(game);
  }
}

function movedBy(game, fighter = game.player, ticks = 10) {
  const from = fighter.x;
  wait(game, ticks);

  return fighter.x - from;
}

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe('whoever stands in the bat stream', () => {
  it('is pushed to the left, slower than he can walk', () => {
    const { game } = streamAt(120);

    expect(movedBy(game)).toBeCloseTo(-10 * BAT_STREAM.push, 6);
    expect(BAT_STREAM.push).toBeLessThan(1.55 / 2);
  });

  it('is not where he is in the air, just out of the water, or behind something solid', () => {
    const { game, left } = streamAt(120);

    game.player.airborne = true;
    expect(movedBy(game)).toBe(0);
    Object.assign(game.player, { airborne: false, invincible: 30 });
    expect(movedBy(game)).toBe(0);
    standAt(game, game.player, left + 960);
    expect(movedBy(game)).toBe(0);
  });

  it('is pushed as a raider too, but never as fast as that raider walks', () => {
    const { game, left } = streamAt(120);
    const heavy = standAt(game, spawnEnemy(game, 'shield', left + 140), left + 140);

    const moved = -movedBy(game, heavy) / 10;
    expect(moved).toBeGreaterThan(0);
    expect(moved).toBeLessThan(heavy.def.speed);
  });

  it('is never the boss they belong to', () => {
    const { game, left } = streamAt(120);
    game.boss = standAt(game, spawnEnemy(game, 'khan', left + 140), left + 140);

    expect(movedBy(game, game.boss)).toBe(0);
  });

  it('is hurt by none of it', () => {
    const { game } = streamAt(120);
    const { hp } = game.player;

    wait(game, 400);
    expect(game.player.hp).toBe(hp);
  });
});

describe('the ground under the stream', () => {
  it('lets no one be pushed off an edge or into a gap', () => {
    const { game, left } = streamAt(306);

    wait(game, 200);
    expect(game.player.x).toBeGreaterThanOrEqual(left + 300);

    standAt(game, game.player, left + 570);
    wait(game, 200);
    expect(game.player.x).toBeGreaterThanOrEqual(left + 560);
  });

  it('carries him down a step no higher than he walks', () => {
    const { game, left } = streamAt(704);

    wait(game, 30);
    expect(game.player.x).toBeLessThan(left + 700);
  });
});

describe('the round of a fire', () => {
  it('shelters who stands in it, raider or hero', () => {
    const { game, left } = streamAt(230);
    const raider = standAt(game, spawnEnemy(game, 'knife', left + 170), left + 170);

    expect(movedBy(game)).toBe(0);
    expect(movedBy(game, raider)).toBe(0);
  });

  it('is none under a lamp that only shines', () => {
    const { game } = streamAt(640);

    expect(movedBy(game)).toBeLessThan(0);
  });
});
