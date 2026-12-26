import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { crossLake, raidersIn, twoAboard } from '../../support/gallop-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(7);
});

afterEach(() => {
  Math.random = originalRandom;
});

function cross(game) {
  const seen = { modes: new Set(), kinds: new Set(), wet: 0, idle: 0 };
  let empty = 0;
  const ticks = crossLake(game, (_, raft) => {
    seen.modes.add(game.gallop.horse.mode);
    game.boats.forEach(({ kind }) => seen.kinds.add(kind));
    seen.wet += heroesOf(game).some((hero) => hero.y > raft.y) ? 1 : 0;
    empty = raidersIn(game).length ? 0 : empty + 1;
    seen.idle = Math.max(seen.idle, empty);
  });

  return { ...seen, ticks, raft: game.boats[0] };
}

describe('the lake crossed at a gallop by two heroes', () => {
  it('takes about a minute, dry, behind the horse, with three fights on the way', () => {
    const game = twoAboard();
    const { raft, ticks, modes, kinds, wet, idle } = cross(game);

    expect(ticks / 60).toBeGreaterThan(38);
    expect(ticks / 60).toBeLessThan(75);
    expect(raft.x + raft.width).toBe(game.gallop.lake.to);
    expect([...modes]).toEqual(expect.arrayContaining(['far', 'coming', 'pulling', 'landed']));
    expect([...kinds]).toEqual(expect.arrayContaining(['npBuffaloRaft', 'npLogRaft']));
    expect(wet).toBe(0);
    expect(idle / 60).toBeLessThan(12);
    heroesOf(game).forEach((hero) => expect(hero.x).toBeGreaterThan(raft.x));
  }, 30_000);

  it('is ridden with the raft, the rope and the horse in sight', () => {
    const game = twoAboard();
    for (let i = 0; i < 900; i++) {
      runTicks(game, 1);
    }

    const [raft] = game.boats;
    const { horse } = game.gallop;

    expect(horse.mode).toBe('pulling');
    expect(raft.x).toBeGreaterThan(game.camera.x);
    expect(horse.x + 30).toBeLessThan(game.camera.x + 384);
  }, 30_000);

  it.each([0, 1])(
    'leaves neither on the jetty while the other is aboard already (hero %i)',
    (i) => {
      const game = twoAboard();
      const [raft] = game.boats;
      const { lake } = game.gallop;
      const late = heroesOf(game)[i];
      late.x = lake.from - 50;
      runTicks(game, 600);
      expect(game.gallop.horse.mode).toBe('waiting');
      expect(raft.x).toBe(lake.from);

      const { hp } = late;
      late.x = lake.from + 60;
      runTicks(game, 120);
      expect(game.gallop.horse.mode).toBe('pulling');
      expect(raft.x).toBeGreaterThan(lake.from);
      expect(late.hp).toBe(hp);
    },
  );

  it('is drawn off all the same if one of them never comes', () => {
    const game = twoAboard();
    game.partner.x = game.gallop.lake.from - 50;
    runTicks(game, 1300);

    expect(game.gallop.horse.mode).toBe('pulling');
    expect(game.partner.x).toBeGreaterThan(game.boats[0].x);
  });

  it('gives no blow anything of his to strike: Balaha is no fighter', () => {
    const game = twoAboard();
    runTicks(game, 400);

    expect(game.fighters).not.toContain(game.gallop.horse);
    expect(game.fighters.every(({ x, y }) => Number.isFinite(x) && Number.isFinite(y))).toBe(true);
  });
});
