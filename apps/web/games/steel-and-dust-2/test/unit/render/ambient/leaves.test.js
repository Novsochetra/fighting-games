import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { drawAmbient } from '../../../../src/render/scene/ambient/index.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';
import {
  ALL_COLORS,
  SAMPLE_EFFECTS,
  rectsOf,
  recordEffect,
  ticksUpTo,
} from './ambient-recorder.js';

const leaves = SAMPLE_EFFECTS.leaves;
const oneLeaf = { kind: 'leaves', plane: 'front', count: 1, drift: 0, wind: 0 };

describe('ambient leaves', () => {
  it('fall, then wrap from the bottom of the view back to the top', () => {
    const heights = ticksUpTo(1500, 5)
      .map((tick) => rectsOf(oneLeaf, { tick })[0])
      .filter(Boolean)
      .map((rect) => rect.y);
    const steps = heights.slice(1).map((y, i) => y - heights[i]);
    expect(Math.max(...heights)).toBeGreaterThan(VIEW_HEIGHT - 8);
    expect(Math.min(...heights)).toBeLessThan(4);
    expect(steps.filter((step) => step < 0).length).toBeGreaterThan(0);
    expect(steps.filter((step) => step > 0).length).toBeGreaterThan(steps.length * 0.8);
  });

  it('are carried sideways by the wind, which a camera moving along with it cancels', () => {
    const calm = { ...leaves, wind: 0, drift: 1 };
    const windy = { ...leaves, wind: 0.25, drift: 1 };
    expect(recordEffect(windy, { tick: 100, cameraX: 25 }).log).toEqual(
      recordEffect(calm, { tick: 100 }).log,
    );
    expect(recordEffect(windy, { tick: 100 }).log).not.toEqual(
      recordEffect(calm, { tick: 100 }).log,
    );
  });

  it('tumble between a flat and an upright shape, each with a 1px highlight', () => {
    const shapes = new Set();
    for (const tick of ticksUpTo(120, 4)) {
      const rects = rectsOf(leaves, { tick });
      for (let i = 0; i < rects.length; i += 2) {
        shapes.add(`${rects[i].width}x${rects[i].height}`);
        expect([rects[i + 1].width, rects[i + 1].height]).toEqual([1, 1]);
        expect(rects[i + 1].color).not.toBe(rects[i].color);
      }
    }

    expect([...shapes].sort()).toEqual(['1x2', '2x1']);
  });

  it("fall as a road's own painted leaves, tumbling frame by frame", () => {
    const pictures = [
      ['gold-0', 'gold-1', 'gold-2'],
      ['red-0', 'red-1', 'red-2'],
    ];
    const sprites = picturesOf(Object.fromEntries(pictures.flat().map((name) => [name, [4, 3]])));
    const effects = [{ ...leaves, count: 6, pictures }];
    const drawnAt = (tick) => {
      const recorder = pictureRecorder();
      const air = { effects, plane: 'front', tick, cameraX: 0, colors: ALL_COLORS, sprites };
      drawAmbient(recorder.painter, air);
      expect(recorder.rects).toEqual([]);

      return recorder.drawn;
    };
    const names = new Set(
      ticksUpTo(120, 4).flatMap((tick) => drawnAt(tick).map(({ name }) => name)),
    );

    expect([...names].sort()).toEqual(pictures.flat().sort());
    expect(drawnAt(0).every(({ blend }) => blend === 'source-over')).toBe(true);
  });

  it('are petals where a road asks for them, never a level dash', () => {
    for (const tick of ticksUpTo(120, 4)) {
      const rects = rectsOf({ ...oneLeaf, shapes: 'petals' }, { tick });
      const rows = rects.map(({ y, height }) => [y, y + height]).flat();
      const tall = rects.length ? Math.max(...rows) - Math.min(...rows) : 2;
      expect(tall).toBe(2);
    }
  });

  it('are drawn in shapes of their own, turned either way, where a road asks for them', () => {
    const drawn = new Set();
    for (const tick of ticksUpTo(120, 4)) {
      for (let seen = 1; seen <= 3; seen++) {
        const one = (count) => rectsOf({ ...oneLeaf, count, shapes: true }, { tick });
        const own = one(seen).slice(one(seen - 1).length);
        const [first] = own;
        drawn.add(own.map((rect) => `${rect.x - first.x},${rect.y - first.y}`).join(' '));
      }
    }

    expect(drawn.size).toBeGreaterThanOrEqual(4);
  });

  it('come in three sizes as chaff on the wind, few of them big', () => {
    const areas = ticksUpTo(120, 4).flatMap((tick) =>
      rectsOf({ ...leaves, count: 15, fleck: 'chaff' }, { tick })
        .filter((_, i) => i % 2 === 0)
        .map(({ width, height }) => width * height),
    );
    const share = (area) => areas.filter((one) => one === area).length / areas.length;

    expect([...new Set(areas)].sort()).toEqual([1, 2, 6]);
    expect(share(6)).toBeLessThan(0.35);
  });

  it('cycle through the forest leaf colors', () => {
    const emberWoods = PAINTED_THEMES.emberWoods.ambient;
    const bodies = new Set();
    for (const tick of ticksUpTo(600, 30)) {
      const rects = rectsOf(leaves, { tick, colors: emberWoods });
      rects.filter((_, i) => i % 2 === 0).forEach((rect) => bodies.add(rect.color));
    }

    expect([...bodies].sort()).toEqual([...emberWoods.leaves].sort());
  });
});
