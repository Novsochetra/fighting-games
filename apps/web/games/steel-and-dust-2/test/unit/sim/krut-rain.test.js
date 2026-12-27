import { describe, expect, it } from 'vitest';
import { FEATHER } from '../../../src/sim/hazards/krut-feathers.js';
import { RAIN, rainFeathers, rankColumns } from '../../../src/sim/hazards/krut-rain.js';
import { dropKeepsake } from '../../../src/sim/hazards/krut-keepsake.js';
import { krutArena } from '../../support/krut-arena.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { runTicks } from '../../support/test-game.js';

const RANKS = [0, 1, 2, 3, 4];

function rankOf(rank) {
  const { game, krut } = krutArena();
  rainFeathers(game, krut, rank);

  return { game, feathers: game.projectiles.filter(({ kind }) => kind === 'krutRain') };
}

// Bug: a rank fell and came apart as one row, the same picture ten times over.
describe('the feathers that come down in ranks', () => {
  it('neither fall nor come apart all at once', () => {
    for (const rank of RANKS) {
      const { game, feathers } = rankOf(rank);

      expect(feathers).toHaveLength(rankColumns(game, rank).length);
      expect(new Set(feathers.map(({ time }) => time)).size).toBeGreaterThan(2);
      expect(new Set(feathers.map(({ fades }) => fades)).size).toBeGreaterThan(4);
    }
  });

  it('never come sooner than their mark warned of', () => {
    for (const rank of RANKS) {
      expect(Math.max(...rankOf(rank).feathers.map(({ time }) => time))).toBeLessThanOrEqual(0);
    }

    expect(RAIN.warn).toBeGreaterThanOrEqual(40);
    expect(FEATHER.damage).toBeGreaterThan(0);
  });
});

function keepsakeOf(arena) {
  dropKeepsake(arena.game, arena.krut);

  return arena.game.projectiles.find(({ kind }) => kind === 'krutKeepsake');
}

describe('the one feather that leaves his wing', () => {
  it('rocks down to the floor, on the side of the middle, and lies there', () => {
    const arena = krutArena({ at: 300 });
    const stood = arena.krut.x;
    const feather = keepsakeOf(arena);
    const seen = [];
    for (let i = 0; i < 400 && !feather.lies; i++) {
      runTicks(arena.game, 1);
      seen.push(feather.x);
    }

    const ways = seen.slice(1).map((x, i) => Math.sign(x - seen[i]));
    expect(feather.x).toBeLessThan(stood);
    expect(ways).toContain(1);
    expect(ways).toContain(-1);
    expect(feather).toMatchObject({ lies: true, y: feather.rest.y });

    const lain = { x: feather.x, y: feather.y };
    runTicks(arena.game, 60);
    expect(feather).toMatchObject(lain);
  });

  it('comes to rest on the stone beside him where the road has one', () => {
    const { game, krut, left } = krutArena({ court: openCourt() });
    const stone = game.stage && keepsakeOf({ game, krut });
    closeCourt();

    expect(stone.rest.x).toBeGreaterThan(left);
    expect(stone.rest.y).toBeGreaterThan(krut.y - 62);
  });
});
