import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../../src/art/painted-themes/index.js';
import { drawBroken } from '../../../../../src/render/scene/breaking/index.js';
import { drawStoneWarning } from '../../../../../src/render/scene/breaking/stone-warning.js';

const LEDGE = 192;
const PLANK = { x: 100, y: 88, look: 'slab', state: 'gone', fellAt: 1000 };
const terrain = { heights: Array.from({ length: 6400 }, () => LEDGE), platforms: [] };
const sheet = { image: { name: 'roof-chunks', width: 192, height: 192 }, ready: true };

function drawnAt(
  tickCount,
  { planks = [PLANK], blocks = [], shallows = [], theme, cameraX = 0, dust = {} } = {},
) {
  const stones = [];
  const rects = [];
  const painter = {
    context: {
      drawImage: (...args) => stones.push({ foot: args[6] + args[8] }),

      fillRect(x, y, width, height) {
        rects.push({ x, y, width, height, color: this.fillStyle });
      },
    },
  };
  const game = { tickCount, terrain, fallingPlanks: planks, fallingBlocks: blocks };
  const backdrop = {
    zoneScenes: { fx: { 'roof-chunks': sheet, ...dust } },
    fallingBlocks: { chunks: 'roof-chunks' },
  };
  drawBroken(painter, {
    game,
    backdrop,
    mission: { lakeProps: 'preahKhan', shallows, theme },
    cameraX,
  });

  return { stones, rects };
}

describe('a stretch of stone roof that broke', () => {
  it('lies as rubble on the floor under it, seconds after', () => {
    const { stones, rects } = drawnAt(1300);

    expect(stones.length).toBeGreaterThan(8);
    expect(stones.every(({ foot }) => foot === LEDGE)).toBe(true);
    expect(rects).toEqual([]);
  });

  it('loses a few of its stones to the water before the ledge, with a splash', () => {
    const pool = { shallows: [{ from: 0, to: 400 }] };
    const splashes = Array.from({ length: 60 }, (_, i) => drawnAt(1000 + i, pool).rects.length);

    expect(Math.max(...splashes)).toBeGreaterThan(6);
    expect(drawnAt(1300, pool).stones.length).toBeLessThan(drawnAt(1300).stones.length);
    expect(drawnAt(1300, pool).stones.every(({ foot }) => foot === LEDGE)).toBe(true);
  });

  it('throws up water of the colours of the zone it falls in', () => {
    const { wade } = PAINTED_THEMES.preahKhan.pools.hall;
    const plank = { ...PLANK, x: 5528 };
    const shallows = [{ from: 5040, to: 6384 }];
    const galleries = { shallows, planks: [plank], theme: 'preahKhan', cameraX: 5400 };
    const splashes = Array.from({ length: 60 }, (_, i) => drawnAt(1000 + i, galleries).rects);
    const colors = splashes.flat().map(({ color }) => color);

    expect(new Set(colors)).toEqual(new Set([wade.foam, wade.pale, wade.ring]));
  });

  it('pours its dust down to the floor, never past it', () => {
    const spill = { image: { width: 92, height: 72 } };
    const frames = Array.from({ length: 9 }, (_, i) => [`stone-spill-${i}`, spill]);
    const plank = { ...PLANK, y: 161 };
    const { stones } = drawnAt(1000, { planks: [plank], dust: Object.fromEntries(frames) });
    const without = drawnAt(1000, { planks: [plank] }).stones;

    expect(stones).toHaveLength(without.length + 1);
    expect(Math.max(...stones.map(({ foot }) => foot))).toBe(LEDGE);
  });

  it('is nothing while it is whole, or where boards drop whole', () => {
    expect(drawnAt(1300, { planks: [{ ...PLANK, fellAt: undefined }] }).stones).toEqual([]);
    expect(drawnAt(1300, { planks: [{ ...PLANK, look: 'gate' }] }).stones).toEqual([]);
  });

  it('is as the plug that struck the floor: a few stones round where it fell', () => {
    const blocks = [{ x: 200, floor: 152, state: 'gone', fellAt: 1000 }];
    const { stones } = drawnAt(1010, { planks: [], blocks });

    expect(stones.length).toBeGreaterThanOrEqual(4);
    expect(stones.length).toBeLessThanOrEqual(6);
  });
});

describe('the warning of a stretch of stone', () => {
  const marksAt = (time) => {
    const marks = [];
    const context = { fillRect: (x, y, width, height) => marks.push({ x, y, width, height }) };
    drawStoneWarning(context, { plank: { x: 100, y: 88, time }, width: 48, terrain });

    return marks;
  };

  it('grows: cracks reach further down it, more grit falls out under it', () => {
    const inside = (marks) => marks.filter(({ y }) => y >= 88 && y < 121).length;
    const under = (marks) => marks.filter(({ y }) => y > 121).length;

    expect(inside(marksAt(40))).toBeGreaterThan(inside(marksAt(12)) * 2);
    expect(under(marksAt(40))).toBeGreaterThan(under(marksAt(8)));
  });

  it('keeps to the stretch that will fall, no bar over its walked line', () => {
    const marks = marksAt(45);

    expect(marks.every(({ width }) => width <= 2)).toBe(true);
    expect(marks.filter(({ y }) => y >= 88).every(({ x }) => x > 66 && x < 134)).toBe(true);
  });
});
