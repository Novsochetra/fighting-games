import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR_ECLIPSE } from '../../../../../src/data/backdrops/banteay-chhmar-eclipse.js';
import { drawEclipseOnRoad } from '../../../../../src/render/scene/eclipse/draw-on-road.js';
import { fleckNow, fleckSpots } from '../../../../../src/render/scene/eclipse/flecks.js';
import { rimOf } from '../../../../../src/render/scene/eclipse/rims.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';
import { FLOOR, litRoad, stonePicture } from '../../../../support/lit-road.js';
import { createPixelCanvas } from '../../../../support/pixel-canvas.js';

const COLORS = ['#ffc684', '#c4804a'];

function drawn(scene) {
  const canvas = createPixelCanvas(384, 216);
  drawEclipseOnRoad(createPainter(canvas.getContext('2d'), createPixelCanvas), scene);

  return canvas;
}

const paintedRows = (canvas) =>
  Array.from({ length: 216 }, (_, y) => y).filter((y) =>
    Array.from({ length: 384 }, (_, x) => canvas.pixel(x, y)[3]).some((cover) => cover > 0),
  );

function withFlecks(scene, group) {
  const { eclipse } = scene.backdrop;
  eclipse.zones = { sanctuary: { ...eclipse.zones.sanctuary, flecks: [group] } };

  return scene;
}

describe('the bronze edge toward the last of the sun', () => {
  it('lies on the edges turned up and to the left, and on no other', () => {
    const picture = createPixelCanvas(30, 30);
    picture.getContext('2d').drawImage(stonePicture(20, 20), 5, 5);
    const rim = rimOf(createPixelCanvas, picture, { colors: COLORS });
    const cover = (x, y) => rim.pixel(x, y)[3];

    expect([cover(5, 12), cover(12, 5)]).toEqual([1, 1]);
    expect([cover(6, 12), cover(12, 6)].every((each) => each > 0.3 && each < 0.6)).toBe(true);
    expect([cover(24, 12), cover(12, 24), cover(12, 12), cover(4, 12)]).toEqual([0, 0, 0, 0]);
  });

  it('is not where a stretch of road is cut from the one before it, or from a wall that goes on over the screen', () => {
    const rim = rimOf(createPixelCanvas, stonePicture(20, 20), { colors: COLORS, cut: true });

    const cover = ([x, y]) => rim.pixel(x, y)[3];
    const cutSides = [
      [0, 12],
      [1, 12],
      [12, 0],
      [12, 1],
    ];

    expect(cutSides.map(cover)).toEqual([0, 0, 0, 0]);
  });

  it('is on the road at totality and gone under a whole sun', () => {
    expect(paintedRows(drawn(litRoad({ phase: 1 })))).toEqual([FLOOR, FLOOR + 1]);
    expect(paintedRows(drawn(litRoad({ phase: 0 })))).toEqual([]);
  });
});

describe('the flecks of light under leaves', () => {
  const group = { at: 100, rise: 34, width: 90, height: 60 };

  it('lie on the stone alone, never on the air over it', () => {
    const rows = paintedRows(drawn(withFlecks(litRoad({ phase: 0.5 }), group)));

    expect(rows.length).toBeGreaterThan(10);
    expect(Math.min(...rows)).toBeGreaterThanOrEqual(FLOOR);
  });

  it('lie on whatever stands behind the road where they are asked onto a wall', () => {
    const rows = paintedRows(drawn(withFlecks(litRoad({ phase: 0.5 }), { ...group, on: 'wall' })));

    expect(Math.min(...rows)).toBeLessThan(FLOOR);
  });

  it('are none at totality', () => {
    expect(paintedRows(drawn(withFlecks(litRoad({ phase: 1 }), group)))).toEqual([
      FLOOR,
      FLOOR + 1,
    ]);
  });

  it('stand apart in a group that is thickest in its middle, and stir by a pixel or two', () => {
    const spots = fleckSpots(group, 3);
    const steps = spots.map((spot) => {
      const [first, next] = [10, 11].map((frame) => fleckNow(spot, { frame, phase: 0.7 }));

      return Math.abs(first.x - next.x);
    });

    expect(spots.length).toBeGreaterThan(12);
    expect(Math.max(...steps)).toBeLessThanOrEqual(1);
    expect(spots.every(({ x, y }) => x >= 0 && x < 96 && y >= 0 && y < 60)).toBe(true);
  });

  it('are laid out in every zone that asks inside that zone', () => {
    const groups = Object.values(BANTEAY_CHHMAR_ECLIPSE.eclipse.zones).flatMap(
      ({ flecks = [] }) => flecks,
    );

    expect(groups.length).toBeGreaterThan(10);
    expect(
      groups.every(({ at, rise, width, height }) =>
        [at, rise, width, height].every(Number.isInteger),
      ),
    ).toBe(true);
  });
});

describe('a road with a sun of its own painting', () => {
  it('gets nothing of all this', () => {
    const { context, log } = createRecordingContext({});
    const { game, mission } = litRoad();
    drawEclipseOnRoad({ context }, { game, mission, backdrop: {}, cameraX: 0 });
    drawEclipseOnRoad({ context }, { game, mission, backdrop: undefined, cameraX: 0 });

    expect(log).toEqual([]);
  });
});
