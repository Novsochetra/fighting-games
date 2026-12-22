import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import {
  drawFloodDrift,
  drawFlyingBlocks,
  drawSpout,
  drawSpoutMark,
  drawStandingBlocks,
} from '../../../../src/render/fx/flood-hazards.js';
import { DRIFT_RISE } from '../../../../src/sim/hazards/flood-drift.js';
import { STEP_BLOCK } from '../../../../src/sim/hazards/step-blocks.js';
import { drawnRects, recordingPainter } from './fx-recorder.js';

const every = (value) => Object.fromEntries(Object.keys(FX_SPRITES).map((name) => [name, value]));
const SHEETS = {
  images: Object.fromEntries(Object.keys(FX_SPRITES).map((name) => [name, { name }])),
  ready: every(true),
  tints: new Map(),
};

function drawnBy(draw, subject) {
  const { painter, log } = recordingPainter();
  draw(painter, subject, SHEETS);

  return { rects: drawnRects(log), images: log.filter((entry) => entry.startsWith('drawImage')) };
}

describe('a spout', () => {
  const at = (time, under = 0) => ({ x: 100, y: 152, time, under });

  it('boils under the red of a danger on the paving, and bursts over it', () => {
    const mark = drawnBy(drawSpoutMark, at(-20));
    expect(mark.rects.length).toBeGreaterThan(0);
    expect(mark.images).toHaveLength(1);
    expect(drawnBy(drawSpout, at(-20)).images).toEqual([]);

    expect(drawnBy(drawSpoutMark, at(6))).toEqual({ rects: [], images: [] });
    expect(drawnBy(drawSpout, at(6)).images).toHaveLength(1);
  });

  it('boils on the water where the flood covers the paving', () => {
    expect(drawnBy(drawSpoutMark, at(-20, 4)).images).toEqual([]);
    const { rects, images } = drawnBy(drawSpout, at(-20, 4));
    expect(images).toHaveLength(1);
    expect(Math.min(...rects.map(({ y }) => y))).toBeLessThan(148);
  });
});

describe("a spout where the water shows at the road's back", () => {
  const at = (time) => ({ x: 100, y: 152, time, under: 0, behind: 143 });

  it('boils in that water while the red of the danger stays on the paving', () => {
    const { rects, images } = drawnBy(drawSpoutMark, at(-20));
    expect(images).toHaveLength(1);
    expect(Math.max(...rects.map(({ y, height }) => y + height))).toBeGreaterThan(152);
  });

  it('bursts out of it and runs over the kerb', () => {
    const { rects, images } = drawnBy(drawSpout, at(24));
    expect(images).toHaveLength(1);
    expect(rects.some(({ y }) => y > 154)).toBe(true);
    expect(drawnBy(drawSpout, { ...at(24), behind: null }).rects).toEqual([]);
  });
});

describe('a thrown block', () => {
  const game = (block) => ({ game: { stepBlocks: [block] }, sheets: SHEETS });
  const show = (draw, block) => {
    const { painter, log } = recordingPainter();
    draw(painter, game(block));

    return { rects: drawnRects(log), images: log.filter((entry) => entry.startsWith('drawImage')) };
  };
  const flying = { state: 'flies', time: 20, x: 80, y: 60, to: { x: 120, y: 152 } };

  it('has its shadow on the road where it will fall while it is in the air', () => {
    const road = show(drawStandingBlocks, flying);
    expect(road.images).toEqual([]);
    expect(road.rects.every(({ x, width }) => x >= 104 && x + width <= 136)).toBe(true);
    expect(show(drawFlyingBlocks, flying).images).toHaveLength(1);
  });

  it('stands whole, then cracked, and is not drawn in the air any more', () => {
    const standing = { state: 'stands', time: 10, x: 120, y: 152 };
    const [whole] = show(drawStandingBlocks, standing).images;
    const [cracked] = show(drawStandingBlocks, { ...standing, time: STEP_BLOCK.stands - 4 }).images;

    expect(whole).not.toBe(cracked);
    expect(show(drawFlyingBlocks, standing).images).toEqual([]);
  });

  it('is nothing on a road without the Yeak', () => {
    const { painter, log } = recordingPainter();
    drawStandingBlocks(painter, { game: {}, sheets: SHEETS });
    drawFlyingBlocks(painter, { game: {}, sheets: SHEETS });
    drawFloodDrift(painter, { game: { floodDrift: null }, sheets: SHEETS });
    expect(log).toEqual([]);
  });
});

describe('what the high water carries over the causeway', () => {
  const ROW = 148;
  const afloat = { x: 120, y: ROW, kind: 0, time: DRIFT_RISE + 20, sinking: 0 };
  const argumentsOf = (log, name) =>
    log
      .filter((entry) => entry.startsWith(`${name}(`))
      .map((entry) =>
        entry
          .slice(name.length + 1, -1)
          .split(',')
          .map(Number),
      );
  const show = (...pieces) => {
    const { painter, log } = recordingPainter();
    drawFloodDrift(painter, { game: { floodDrift: { pieces } }, sheets: SHEETS });

    return {
      log,
      places: argumentsOf(log, 'translate').map(([x, y]) => ({ x, y })),
      frames: argumentsOf(log, 'drawImage').map(([, x]) => x / FX_SPRITES.floodDrift.frameWidth),
      foam: drawnRects(log),
    };
  };

  it('rides on the water where it is, each piece its own picture', () => {
    const { places, frames } = show(afloat, { ...afloat, x: 260, y: 130, kind: 2 });

    expect(places.map(({ x }) => x)).toEqual([120, 260]);
    expect(Math.abs(places[0].y - ROW)).toBeLessThanOrEqual(2);
    expect(Math.abs(places[1].y - 130)).toBeLessThanOrEqual(2);
    expect(frames).toEqual([0, 2]);
  });

  it('comes up out of the water and goes down in it, cut off at its surface', () => {
    const rowOf = (changes) => show({ ...afloat, ...changes }).places[0].y;
    expect(rowOf({ time: 4 })).toBeGreaterThan(rowOf({ time: 20 }));
    expect(rowOf({ time: 20 })).toBeGreaterThan(rowOf({}));
    expect(rowOf({ sinking: 20 })).toBeGreaterThan(rowOf({ sinking: 4 }));

    const { log } = show({ ...afloat, time: 4 });
    const [[, top, , height]] = argumentsOf(log, 'rect');
    expect(Math.abs(top + height - ROW)).toBeLessThanOrEqual(2);
    expect(log.indexOf('clip()')).toBeGreaterThan(-1);
    expect(log.indexOf('clip()')).toBeLessThan(log.findIndex((entry) => /^drawImage/.test(entry)));
  });

  it('pushes foam before its nose only while it floats', () => {
    const { foam } = show(afloat);
    expect(foam.length).toBeGreaterThan(0);
    expect(foam.every(({ x }) => x > afloat.x)).toBe(true);
    expect(foam.every(({ y }) => y < ROW && y >= ROW - 2)).toBe(true);

    expect(show({ ...afloat, time: 10 }).foam).toEqual([]);
    expect(show({ ...afloat, sinking: 1 }).foam).toEqual([]);
  });
});
