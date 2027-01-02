import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawRun } from '../../../../src/render/fx/prism-hunter-runs.js';
import { createGridContext } from '../../../support/grid-canvas.js';

const SHEETS = {
  images: { hunterBeam: { name: 'along' }, hunterBeamDown: { name: 'down' } },
  ready: { hunterBeam: true, hunterBeamDown: true },
};

function lay(from, to, flow = 0) {
  const grid = createGridContext();
  const drawn = [];
  const context = new Proxy(grid.context, {
    get: (target, name) =>
      name === 'drawImage'
        ? (image, ...box) => {
            drawn.push({ image: image.name, start: box[0], width: box[2], height: box[3] });
            target.drawImage(image, ...box);
          }
        : target[name],
  });
  context.setTransform(2, 0, 0, 2, 0, 0);
  drawRun({ context }, SHEETS, {
    from,
    to,
    name: 'hunterBeam',
    down: 'hunterBeamDown',
    frame: 0,
    flow,
  });

  return { drawn, misses: grid.misses };
}

describe('a run of light between two points', () => {
  it.each([
    ['level', { x: 10, y: 50 }, { x: 110, y: 50 }, 'along'],
    ['leaning', { x: 10, y: 50 }, { x: 110, y: 20 }, 'along'],
    ['back to the left', { x: 110, y: 20 }, { x: 10, y: 50 }, 'along'],
    ['straight down', { x: 10, y: 0 }, { x: 10, y: 100 }, 'down'],
    ['steep', { x: 10, y: 100 }, { x: 40, y: 0 }, 'down'],
  ])('covers all of a %s one, its pixels square', (_, from, to, image) => {
    const { drawn, misses } = lay(from, to);
    const long = drawn.reduce(
      (sum, { width, height }) => sum + (image === 'down' ? height : width),
      0,
    );
    expect(long).toBe(200);
    expect(drawn.every((tile) => tile.image === image)).toBe(true);
    expect(misses).toEqual([]);
  });

  it('runs on with its flow, and begins anew at the end of its strip', () => {
    const { frameWidth } = FX_SPRITES.hunterBeam;
    const { drawn } = lay({ x: 10, y: 50 }, { x: 110, y: 50 }, 30);
    expect(drawn.map(({ start, width }) => [start, width])).toEqual([
      [frameWidth - 30, 30],
      [0, 170],
    ]);
  });

  it('draws nothing where both points are one', () => {
    expect(lay({ x: 10, y: 10 }, { x: 10, y: 10 }).drawn).toEqual([]);
  });
});
