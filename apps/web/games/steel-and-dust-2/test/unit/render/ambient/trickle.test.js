import { describe, expect, it } from 'vitest';
import { ALL_COLORS, rectsOf, ticksUpTo } from './ambient-recorder.js';

const ledge = {
  kind: 'trickle',
  plane: 'back',
  emitters: [{ x: 200, y: 80, fall: 50 }],
  tileWidth: 1000,
  drift: 1,
};

describe('ambient sand trickles', () => {
  const frames = ticksUpTo(3000, 7).map((tick) => rectsOf(ledge, { tick }));

  it('fall from the ledge down to where they land, no further', () => {
    for (const rect of frames.flat()) {
      expect(rect.y).toBeGreaterThanOrEqual(80);
      expect(rect.y + rect.height).toBeLessThanOrEqual(80 + 50 + 1);
      expect(rect.x).toBeGreaterThanOrEqual(199);
      expect(rect.x + rect.width).toBeLessThanOrEqual(202);
    }
  });

  it('run in spells: some moments pour sand and some are still', () => {
    expect(frames.some((rects) => rects.length === 0)).toBe(true);
    expect(frames.some((rects) => rects.length > 5)).toBe(true);
  });

  it('drop grains that speed up as they fall', () => {
    const grainsAt = (tick) =>
      rectsOf(ledge, { tick }).filter(
        (rect) => rect.color === ALL_COLORS.trickle[0] && rect.height <= 2,
      );
    const busiest = ticksUpTo(3000, 7)
      .map(grainsAt)
      .reduce((most, grains) => (grains.length > most.length ? grains : most));
    expect(busiest.length).toBeGreaterThan(4);
    const ys = [...new Set(busiest.map((rect) => rect.y - 80))].sort(
      (first, second) => first - second,
    );
    const gaps = ys.slice(1).map((y, i) => y - ys[i]);
    expect(gaps.at(-1)).toBeGreaterThan(gaps[0]);
  });

  it('stay on their ledge when the camera moves', () => {
    const tick = ticksUpTo(3000, 7).find((at) => rectsOf(ledge, { tick: at }).length > 0);
    const still = rectsOf(ledge, { tick });
    const moved = rectsOf(ledge, { tick, cameraX: 40 });
    expect(moved).toEqual(still.map((rect) => ({ ...rect, x: rect.x - 40 })));
  });
});

describe('dry earth that sifts out of a crack', () => {
  const sifting = { ...ledge, sifts: true };
  const frames = ticksUpTo(1200, 7).map((tick) => rectsOf(sifting, { tick }));

  it('comes down in loose grains, never in an unbroken line', () => {
    const tallest = Math.max(...frames.flat().map(({ height }) => height));

    expect(tallest).toBeLessThanOrEqual(3);
  });

  it('spreads on its way down onto the little heap it has made', () => {
    const wide = (rects) => new Set(rects.map(({ x }) => x)).size;
    const all = frames.flat();
    const [top, foot] = [all.filter(({ y }) => y < 90), all.filter(({ y }) => y > 115)];

    expect(wide(foot)).toBeGreaterThan(wide(top));
    expect(frames.every((rects) => rects.some(({ y, width }) => y === 130 && width > 1))).toBe(
      true,
    );
  });

  it('thins and thickens, and never lands under its floor', () => {
    const counts = frames.map((rects) => rects.length);

    expect(Math.max(...counts)).toBeGreaterThan(Math.min(...counts) * 1.5);
    expect(frames.flat().every(({ y, height }) => y + height <= 131)).toBe(true);
  });
});

describe('sand out of the joints of a slab', () => {
  const slab = (state) => ({ x: 640, state, platform: { width: 48 } });
  const fightOver = (state) => ({ camera: { x: 440 }, fallingPlanks: [slab(state)] });
  const under = { ...ledge, sifts: 'sand', fromSlabs: true };
  const inTheAir = (effect, state) =>
    ticksUpTo(1200, 7)
      .flatMap((tick) => rectsOf(effect, { tick, game: fightOver(state) }))
      .filter(({ y }) => y < 125);

  it('runs while the slab hangs there, and while it shakes', () => {
    expect(inTheAir(under, 'whole').length).toBeGreaterThan(100);
    expect(inTheAir(under, 'shaking').length).toBeGreaterThan(100);
  });

  it('stops with it, and leaves the heap it has made', () => {
    expect(inTheAir(under, 'falling')).toEqual([]);
    expect(inTheAir(under, 'gone')).toEqual([]);
    expect(rectsOf(under, { tick: 7, game: fightOver('gone') }).length).toBeGreaterThan(0);
  });

  it('runs on out of what no slab holds, and with no fight under it', () => {
    const beside = { ...under, emitters: [{ x: 120, y: 80, fall: 50 }] };

    expect(inTheAir(beside, 'gone').length).toBeGreaterThan(100);
    expect(rectsOf(under, { tick: 300 }).some(({ y }) => y < 125)).toBe(true);
  });
});
