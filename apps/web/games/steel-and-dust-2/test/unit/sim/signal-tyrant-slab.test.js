import { describe, expect, it } from 'vitest';
import {
  isOnSlab,
  ownSlab,
  tipSlab,
  turnSlab,
} from '../../../src/sim/bosses/signal-tyrant/slab.js';
import { footingAt, groundAt } from '../../../src/sim/stage/terrain.js';

const ROW = 136;
const PLACES = { slab: { kind: 'slab' }, dig: { from: 60, to: 180 } };

function heightAt(x) {
  if (x < 60 || x >= 220) {
    return ROW;
  }

  return x < 180 ? 200 : 176;
}

function layOut() {
  const platforms = [
    { kind: 'slab', x: 100, y: ROW, width: 96 },
    { kind: 'plank', x: 300, y: 90, width: 40 },
  ];
  // the hole with a lower step at its right end, and the floor round it
  const heights = Array.from({ length: 400 }, (_, x) => heightAt(x));
  const game = { terrain: { platforms, heights } };
  const before = platforms[0];

  return { game, before, tipping: ownSlab(game, PLACES) };
}

const turn = (tipping, ticks) => Array.from({ length: ticks }).forEach(() => turnSlab(tipping));

// the highest step under a place, as whoever stands there has it
const rowUnder = ({ steps }, x) =>
  steps.filter((step) => x >= step.x && x < step.x + step.width).map(({ y }) => y)[0];

describe('the slab over the ship', () => {
  it("is the run's own copy, so the mission's own stone never moves", () => {
    const { game, before, tipping } = layOut();
    tipSlab(tipping, 1);
    turn(tipping, 20);
    expect(before.y).toBe(ROW);
    expect(game.terrain.platforms).toContain(tipping.slab);
    expect(game.terrain.platforms).not.toContain(before);
  });

  it.each([
    ['right', 1],
    ['left', -1],
  ])('goes down at its %s end, and carries who stands on it at a slope', (name, side) => {
    const { tipping } = layOut();
    tipSlab(tipping, side);
    turn(tipping, 20);
    const [left, right] = [rowUnder(tipping, 104), rowUnder(tipping, 190)];
    expect((right - left) * side).toBeGreaterThan(6);
    expect(tipping.slab.art).toBe(side > 0 ? 'slabRight2' : 'slabLeft2');
  });

  it('turns back after a while and lies as it did', () => {
    const { tipping } = layOut();
    tipSlab(tipping, 1);
    turn(tipping, 200);
    expect(tipping).toMatchObject({ time: null, slab: { y: ROW, art: undefined } });
    expect(new Set(tipping.steps.map(({ y }) => y))).toEqual(new Set([ROW]));
  });

  it('has no crack at its ends for a running hero to fall through', () => {
    const { game } = layOut();
    const steps = game.terrain.platforms.filter(({ kind }) => kind === 'slabStep');
    expect(Math.min(...steps.map(({ x }) => x))).toBe(91);
    expect(Math.max(...steps.map(({ x, width }) => x + width))).toBe(205);
  });

  it('counts the dig as paved from wall to wall while he is fought', () => {
    const { game } = layOut();
    const rows = [20, 60, 120, 200, 219, 300].map((x) => footingAt(game.terrain, x));
    expect(rows).toEqual(Array(6).fill(ROW));
    expect(groundAt(game.terrain, 120)).toBe(200);
  });

  it('knows who stands well on it', () => {
    const { tipping } = layOut();
    expect([101, 110, 190, 195].map((x) => isOnSlab(tipping, x))).toEqual([
      ...[false, true],
      ...[false, false],
    ]);
  });
});
