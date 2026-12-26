import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import {
  FALSE_NAGA_DRAWERS,
  FALSE_NAGA_MARKS,
} from '../../../../src/render/fx/false-naga-hazards.js';
import { drawDronesBehind } from '../../../../src/render/fx/false-naga-drone.js';
import { SLAB_DROPS } from '../../../../src/sim/hazards/false-naga-slab.js';
import { SHOT_FLIES } from '../../../../src/sim/hazards/false-naga-shots.js';
import { drawnRects, offGrid, recordingPainter } from './fx-recorder.js';

const every = (value) => Object.fromEntries(Object.keys(FX_SPRITES).map((name) => [name, value]));
const SHEETS = {
  images: Object.fromEntries(
    Object.keys(FX_SPRITES).map((name) => [name, { recordingId: () => name }]),
  ),
  ready: every(true),
  tints: new Map(),
};
const ROW = 136;

function drawnBy(draw, shot) {
  const { painter, log } = recordingPainter();
  draw(painter, { x: 100, y: ROW, row: ROW, direction: 1, breakAt: null, ...shot }, SHEETS);

  return {
    log,
    rects: drawnRects(log),
    images: log.filter((entry) => entry.startsWith('drawImage')),
  };
}

const named = ({ images }, name) => images.filter((entry) => entry.includes(name));

describe("the marks of the False Naga's blows", () => {
  it('are wet stones until the shot lands, boiling at the last, and a puddle after', () => {
    const before = drawnBy(FALSE_NAGA_MARKS.falseNagaShot, { time: -20 });
    const last = drawnBy(FALSE_NAGA_MARKS.falseNagaShot, { time: SHOT_FLIES - 10 });
    const after = drawnBy(FALSE_NAGA_MARKS.falseNagaShot, { time: SHOT_FLIES + 2 });

    expect(named(before, 'falseNagaTell')).toHaveLength(1);
    expect(before.rects).toEqual([]);
    expect(last.rects.length).toBeGreaterThan(0);
    expect(offGrid(last.rects)).toEqual([]);
    expect(after.rects).toEqual([]);
    expect(named(after, 'falseNagaPuddle')).toHaveLength(1);
  });

  it('lay no water on top of a slab: its grit hops from the first, and it boils at the last', () => {
    const onSlab = (time) => drawnBy(FALSE_NAGA_MARKS.falseNagaShot, { time, isOnSlab: true });

    expect(onSlab(-10).images).toEqual([]);
    expect(onSlab(-10).rects.length).toBeGreaterThan(0);
    expect(named(onSlab(SHOT_FLIES - 10), 'falseNagaTell')).toHaveLength(1);
    expect(onSlab(SHOT_FLIES + 2).images).toEqual([]);
  });

  it('show where a column will stand, and go as the water comes', () => {
    expect(
      named(drawnBy(FALSE_NAGA_MARKS.falseNagaColumn, { time: -30 }), 'falseNagaTell'),
    ).toHaveLength(1);
    expect(drawnBy(FALSE_NAGA_MARKS.falseNagaColumn, { time: 2 }).images).toEqual([]);
    expect(drawnBy(FALSE_NAGA_DRAWERS.falseNagaColumn, { time: -30 }).images).toEqual([]);
    expect(drawnBy(FALSE_NAGA_DRAWERS.falseNagaColumn, { time: 2 }).images).toHaveLength(1);
  });

  it('wet the stones where its drones will touch them, once for a string of them', () => {
    const touches = (x, isWater = false) => ({ to: { x, row: ROW, isWater }, since: 0, ticks: 30 });
    const hops = [touches(150), touches(80), touches(10, true)];
    const marksOf = (shot) => drawnBy(FALSE_NAGA_MARKS.falseNagaDrone, { hops, ...shot }).images;

    expect(marksOf({ time: -2, leads: true })).toHaveLength(2);
    expect(marksOf({ time: -2, leads: false })).toEqual([]);
    expect(drawnBy(FALSE_NAGA_DRAWERS.falseNagaDrone, { time: -20 }).images).toEqual([]);

    const onSlab = [{ to: { x: 150, row: ROW - 16 }, since: 0, ticks: 30 }];
    const dry = drawnBy(FALSE_NAGA_MARKS.falseNagaDrone, { hops: onSlab, time: -2, leads: true });
    expect([dry.images.length, dry.rects.length > 0]).toEqual([0, true]);
  });
});

describe('a drone', () => {
  const hops = [
    {
      from: { x: 60, y: ROW, row: ROW },
      to: { x: 140, y: ROW, row: ROW },
      high: 13,
      since: 0,
      ticks: 30,
    },
  ];
  const drone = {
    kind: 'falseNagaDrone',
    hops,
    x: 100,
    y: 120,
    direction: 1,
    time: 15,
    shadow: ROW,
  };

  it('is the painted one alone, with nothing laid round it', () => {
    const { images } = drawnBy(FALSE_NAGA_DRAWERS.falseNagaDrone, drone);

    expect(images).toHaveLength(1);
    expect(images[0]).toContain('falseNagaDrone');
  });

  it('flies behind the snake while it crosses it, and never over it', () => {
    const crossing = { ...drone, crosses: true };
    expect(drawnBy(FALSE_NAGA_DRAWERS.falseNagaDrone, crossing).images).toEqual([]);

    const { painter, log } = recordingPainter();
    const scene = { game: { projectiles: [drone, crossing] }, view: { fxSheets: SHEETS } };
    drawDronesBehind(painter, scene);

    expect(log.filter((entry) => entry.startsWith('drawImage'))).toHaveLength(1);
  });
});

describe('a slab on the backs of its drones', () => {
  const image = { recordingId: () => 'slab', width: 28, height: 16 };
  const road = { backdrop: { tiles: { decks: { theirs: { ready: true, image } } } } };
  const carried = (spec) =>
    drawnBy(
      (painter, slab, sheets) => FALSE_NAGA_MARKS.falseNagaSlab(painter, slab, sheets, road),
      {
        art: 'theirs',
        from: { x: 100, y: ROW },
        time: 60,
        ...spec,
      },
    );

  it('is the very picture that stood there, tilted, on the backs of two drones', () => {
    const { images } = carried({});

    expect(images.filter((entry) => entry.includes('slab')).length).toBeGreaterThan(6);
    expect(carried({ time: 0 }).images.filter((entry) => entry.includes('slab'))).toHaveLength(1);
    expect(images.filter((entry) => entry.includes('falseNagaDrone'))).toHaveLength(2);
    expect(carried({ art: 'nowhere' }).images).toEqual([]);
  });

  it('has no drone under it once the water has closed over it', () => {
    const drones = (time) =>
      carried({ time }).images.filter((entry) => entry.includes('falseNagaDrone'));

    expect(drones(SLAB_DROPS)).toHaveLength(2);
    expect(drones(SLAB_DROPS + 4)).toEqual([]);
  });

  it('comes back on the freed water, with no drone', () => {
    const { images } = carried({ comes: true, place: { x: 100, y: ROW } });

    expect(images.filter((entry) => entry.includes('falseNagaDrone'))).toEqual([]);
    expect(images.filter((entry) => entry.includes('falseNagaSwell'))).toHaveLength(1);
  });
});

describe('a hot shot', () => {
  const flown = (time, x = 160) =>
    drawnBy(FALSE_NAGA_DRAWERS.falseNagaShot, { time, x, from: { x: 100, y: 60 }, high: 20 });

  it('is seen from the jaw to the stones, and its burst takes its place', () => {
    const seen = [-1, 0, SHOT_FLIES - 1, SHOT_FLIES + 4].map(
      (time) => named(flown(time), 'falseNagaShot').length,
    );

    expect(seen).toEqual([0, 1, 1, 0]);
  });

  it('flies heart first, whichever way it was spat', () => {
    const turned = (x) => flown(12, x).log.some((entry) => entry.startsWith('scale(-'));

    expect([turned(160), turned(40)]).toEqual([false, true]);
  });
});
