import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { crossLake, raidersIn, twoAboard } from '../../support/gallop-game.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
// how far Balaha reaches behind and before his withers, and half a raider's width
const HORSE = { back: 42, front: 34 };
const RAIDER = 12;
const TOWING = new Set(['waiting', 'pulling']);

beforeEach(() => {
  Math.random = seededRandom(11);
});

afterEach(() => {
  Math.random = originalRandom;
});

const crossesHim = (horse, left, right) =>
  right > horse.x - HORSE.back && left < horse.x + HORSE.front;

// every wave as it came: when, from where, and how long the raft had been clear of raiders
function wavesOf(game) {
  const waves = [];
  let clear = 0;
  let last = -1;
  crossLake(game, () => {
    const { waveIndex, spawnQueue } = game.stage;
    if (waveIndex !== last && game.stage.zoneIndex === game.gallop.index) {
      last = waveIndex;
      waves.push({ clear, sides: spawnQueue.map(({ side }) => side), beat: game.gallop.run.beat });
    }

    clear = raidersIn(game).length || spawnQueue.length ? 0 : clear + 1;
  });

  return waves;
}

describe('the fights on the raft at a gallop', () => {
  it('never put a raider or his boat across Balaha while he draws the raft', () => {
    const game = twoAboard();
    const crossed = [];
    crossLake(game, () => {
      const { horse } = game.gallop;
      if (!TOWING.has(horse.mode)) {
        return;
      }

      for (const { x, kind } of raidersIn(game)) {
        if (crossesHim(horse, x - RAIDER, x + RAIDER)) {
          crossed.push(`${kind} at ${Math.round(x - horse.x)}`);
        }
      }

      for (const boat of game.boats.filter((one) => one.raiders)) {
        const { width } = BOAT_KINDS[boat.kind];
        if (crossesHim(horse, boat.x, boat.x + width)) {
          crossed.push(`${boat.kind} at ${Math.round(boat.x - horse.x)}`);
        }
      }
    });

    expect(crossed).toEqual([]);
  }, 30_000);

  it('let the buffalo go well before the deck, to swim off behind both rafts', () => {
    const game = twoAboard();
    const loose = [];
    crossLake(game, (_, raft) => {
      for (const animal of game.gallop.loose) {
        loose.push({ animal, x: animal.x - raft.x, y: animal.y, facing: animal.facing });
      }
    });

    const seen = new Map();
    for (const each of loose) {
      seen.set(each.animal, [...(seen.get(each.animal) ?? []), each]);
    }

    expect(seen.size).toBeGreaterThan(0);
    for (const way of seen.values()) {
      const last = way[way.length - 1];

      expect(way[0].x).toBeLessThan(-30);
      expect(Math.max(...way.map(({ x }) => x))).toBeLessThan(0);
      expect(way[0].y - last.y).toBeGreaterThanOrEqual(20);
      expect(way.length).toBeLessThan(100);
    }
  }, 30_000);

  it('come one at a time, the first from behind only, each after three seconds of calm', () => {
    const waves = wavesOf(twoAboard());

    expect(waves).toHaveLength(3);
    expect(waves[0].sides).toEqual([-1, -1, -1]);
    expect(waves[1].clear).toBeGreaterThanOrEqual(180);
    expect(waves[2].clear).toBeGreaterThanOrEqual(180);
    expect(waves[2].sides).toContain(1);
  }, 30_000);

  it('come each in a way of its own: by raft, with a diver at the bow, down from a tree', () => {
    const game = twoAboard();
    const ways = [new Set(), new Set(), new Set()];
    crossLake(game, () => {
      const { gallop, stage } = game;
      const way = ways[stage.waveIndex];
      if (way && stage.zoneIndex === gallop.index) {
        game.boats.filter(({ raiders }) => raiders).forEach(() => way.add('raft'));
        gallop.climbers.forEach(() => way.add('diver'));
        gallop.perched.forEach(() => way.add('tree'));
      }
    });

    expect(ways.map((way) => [...way].sort())).toEqual([
      ['raft'],
      ['diver', 'raft'],
      ['raft', 'tree'],
    ]);
  }, 30_000);

  it('leave the raiders on the deck room to be counted', () => {
    const game = twoAboard();
    let pairs = 0;
    let packed = 0;
    crossLake(game, (_, raft) => {
      const xs = raidersIn(game)
        .filter(({ x, y }) => y === raft.y && x > raft.x && x < raft.x + raft.width)
        .filter(({ airborne, state }) => !airborne && state === 'walk')
        .map(({ x }) => x)
        .sort((first, second) => first - second);
      for (let i = 1; i < xs.length; i++) {
        pairs++;
        packed += xs[i] - xs[i - 1] < 14 ? 1 : 0;
      }
    });

    expect(packed).toBeLessThanOrEqual(pairs * 0.08);
  }, 30_000);
});
