import { describe, expect, it } from 'vitest';
import { digRooms } from '../../../../src/land/cave/rooms.js';
import { Rng } from '../../../../src/sim/core.js';
import { siteOn, straightRoad } from '../../../support/cave-site.js';

const SEA = -34;
const flat = siteOn(() => 0);
const digs = Array.from({ length: 60 }, (_, seed) =>
  digRooms(flat, { roads: [straightRoad], random: new Rng(seed, 1), seaAboveTop: SEA }),
);

const pairsOf = (rooms) =>
  rooms.flatMap((room, i) => rooms.slice(i + 1).map((other) => [room, other]));

describe('the rooms of a cave', () => {
  it('never run into each other', () => {
    expect(Math.max(...digs.map((rooms) => rooms.length))).toBeGreaterThan(2);
    digs.flatMap(pairsOf).forEach(([room, other]) => {
      const far = Math.hypot(room.x - other.x, room.y - other.y);
      expect(far).toBeGreaterThan(room.wide + other.wide);
    });
  });

  it('have dry floors and a roof of rock', () => {
    digs.flat().forEach(({ high, floor, tall }) => {
      expect(high - floor).toBeGreaterThan(SEA + 2.9);
      expect(high + tall).toBeLessThan(-6.9);
    });
  });

  it('are left out where the sea stands too high', () => {
    const random = new Rng(1, 1);
    expect(digRooms(flat, { roads: [straightRoad], random, seaAboveTop: -5 })).toEqual([]);
  });
});
