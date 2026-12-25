import { describe, expect, it } from 'vitest';
import { pairRooms, windingPath } from '../../../../src/land/cave/tunnels.js';
import { Rng } from '../../../../src/sim/core.js';
import { siteOn } from '../../../support/cave-site.js';

const roomAt = (x, y) => ({ x, y, high: -30 });
const doorAt = (x, high) => ({ x, y: 0, high, wide: 4 });
const ROOMS = [roomAt(0, 0), roomAt(60, 0), roomAt(0, 70), roomAt(80, 80)];

describe('the tunnels between rooms', () => {
  it('reach every room, with one more for a way round', () => {
    const pairs = pairRooms(ROOMS);
    const reached = new Set([0]);
    pairs.forEach(({ from, to }) => {
      expect(reached.has(from)).toBe(true);
      reached.add(to);
    });
    expect(reached.size).toBe(ROOMS.length);
    expect(pairs).toHaveLength(ROOMS.length);
  });

  it('never join the same two rooms twice', () => {
    const names = pairRooms(ROOMS).map(({ from, to }) => [from, to].sort().join());
    expect(new Set(names).size).toBe(names.length);
    expect(pairRooms(ROOMS.slice(0, 2))).toHaveLength(1);
  });

  it('dive under a valley, so they keep a roof', () => {
    const valley = siteOn((x) => (x > 30 && x < 70 ? -30 : 0));
    const path = windingPath(valley, doorAt(0, -12), doorAt(100, -12), { random: new Rng(6, 1) });
    const between = path.slice(1, -1);
    expect(between.some(({ x }) => x > 40 && x < 60)).toBe(true);
    between.forEach(({ x, y, high, wide }) => {
      expect(valley.groundAt(x, y) - high - wide).toBeGreaterThan(3.9);
    });
  });

  it('are never too steep to walk', () => {
    const flat = siteOn(() => 0);
    const path = windingPath(flat, doorAt(0, -12), doorAt(60, -90), { random: new Rng(7, 1) });
    path.slice(1).forEach((point, i) => {
      const far = Math.hypot(point.x - path[i].x, point.y - path[i].y);
      expect(Math.abs(point.high - path[i].high)).toBeLessThan(far * 0.63);
    });
  });
});
