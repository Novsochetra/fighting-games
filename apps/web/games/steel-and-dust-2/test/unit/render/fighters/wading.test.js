import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import {
  drawWaders,
  standOf,
  wadingDrop,
  waterlineOf,
} from '../../../../src/render/fighters/wading.js';
import { drawFoamCollar, drawRunOff } from '../../../../src/render/fighters/water-off-him.js';
import { drawnRects, offGrid, recordingPainter } from '../fx/fx-recorder.js';

const def = ENEMY_TYPES.yeak;
const ROAD = 152;
const flood = (level) => ({ floods: [{ from: 0, to: 900, level, zone: 0, joined: {} }] });
const boss = (fields = {}) => ({ x: 200, y: ROAD, facing: -1, def, ...fields });

describe('where the water cuts a wader off', () => {
  it('is its own surface once that stands over the road, else a little under the road', () => {
    expect(waterlineOf(flood(148), boss())).toBe(148);
    const hidden = waterlineOf(flood(200), boss());
    expect(hidden).toBeGreaterThan(ROAD);
    expect(waterlineOf({}, boss())).toBe(hidden);
  });
});

describe('how far down a wader is', () => {
  it('is all of him as he starts to rise, nothing once he is up', () => {
    const { ticks, depth } = def.surfaces;

    expect(wadingDrop(boss({ surfacing: ticks }))).toBe(depth);
    expect(wadingDrop(boss({ surfacing: ticks * 0.9 }))).toBe(depth);
    expect(wadingDrop(boss({ surfacing: ticks / 2 }))).toBeLessThan(depth);
    expect(wadingDrop(boss({ surfacing: 0 }))).toBe(0);
  });

  it('grows as he wades off, and he is drawn that much lower', () => {
    const leaving = boss({ yielding: { phase: 'wade', time: 9, sunk: 40.4 } });

    expect(standOf({}, leaving, { x: 300, row: 100, foot: 140 })).toMatchObject({
      x: 200,
      y: ROAD + 40,
    });
  });

  it('ends across the flood, whole, on his pedestal', () => {
    const stone = boss({ yielding: { phase: 'rest', time: 1, sunk: 112 } });

    expect(standOf({}, stone, { x: 300, row: 100, foot: 140 })).toMatchObject({
      x: 300,
      y: 100,
      line: null,
    });
    expect(standOf({}, stone, undefined).x).toBe(200);
  });
});

describe('the water a wader wears', () => {
  const stand = { x: 200.3, y: ROAD, facing: -1, line: 148, half: 34 };

  it('is foam round his waist on whole pixels, over the line, longer behind him as he wades', () => {
    const widthOf = (fields) => {
      const { painter, log } = recordingPainter();
      drawFoamCollar(painter, { fighter: boss(fields), stand, tick: 40 });
      const rects = drawnRects(log);
      expect(offGrid(rects)).toEqual([]);
      expect(Math.max(...rects.map(({ y, height }) => y + height))).toBe(148);

      return Math.max(...rects.map(({ x }) => x)) - Math.min(...rects.map(({ x }) => x));
    };

    expect(widthOf({ state: 'walk', walkDirection: 1 })).toBeGreaterThan(
      widthOf({ state: 'idle' }),
    );
  });

  it('is nothing over him while he is still under it', () => {
    const { painter, log } = recordingPainter();
    drawFoamCollar(painter, { fighter: boss({ surfacing: def.surfaces.ticks }), stand, tick: 1 });
    expect(drawnRects(log)).toEqual([]);
  });

  it('runs off him only while he is wet, and never under the water', () => {
    const { painter, log } = recordingPainter();
    drawRunOff(painter, { fighter: boss({ dripping: 0 }), stand, tick: 5 });
    expect(drawnRects(log)).toEqual([]);

    for (let tick = 0; tick < 60; tick++) {
      drawRunOff(painter, { fighter: boss({ dripping: 150 }), stand, tick });
    }

    const rects = drawnRects(log);
    expect(rects.length).toBeGreaterThan(100);
    expect(offGrid(rects)).toEqual([]);
    expect(rects.every(({ y, height }) => y + height <= 148)).toBe(true);
  });
});

describe('a boss who is only a head and two claws', () => {
  it('is not drawn as one who wades, for all that he stands behind the road as they do', () => {
    const { painter, log } = recordingPainter();
    const titan = { ...boss(), def: ENEMY_TYPES.hiveTitan };
    const game = { fighters: [titan], summons: [], terrain: {}, tickCount: 1 };
    drawWaders(painter, { game, view: {}, mission: { zones: [] }, cameraX: 0 });

    expect(log).toEqual([]);
  });
});
