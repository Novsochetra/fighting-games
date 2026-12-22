import { describe, expect, it } from 'vitest';
import { catchMirror, layMirror } from '../../../../../src/render/scene/flood/flood-mirror.js';
import { floodArt, sketchContext } from '../../../../support/flood-art.js';
import { rowAt } from '../../../../support/flood-game.js';

const CAMERA = 1000;
const MAIN = { mirror: 0.6 };
const RUN = { flood: {}, from: 992, to: 1392, row: rowAt(8) };
// the world's transform with the camera there, two device pixels to one of the world's
const LEVEL = { a: 2, e: -CAMERA * 2, f: 0 };

function mirrored(transform, run = RUN, tick = 0) {
  const art = floodArt();
  const context = sketchContext(transform);
  const mirror = catchMirror(context, [run], { art, tick, cameraX: CAMERA });
  layMirror(context, mirror, { main: MAIN, tick });

  return { mirror, art, context };
}

const slicesOf = ({ drawn }) =>
  drawn.flatMap(({ rects }) => rects).sort((one, other) => one.y - other.y);

describe('what the flood shows of what stands over it', () => {
  it('is the frame just over the line, only as wide as the screen, squashed to half', () => {
    const { art } = mirrored(LEVEL);
    const [name, ...at] = [art.drawnOnGlass[0].name, ...art.drawnOnGlass[0].at];
    expect(name).toBe('screen');
    expect(at).toEqual([0, (rowAt(8) - 56) * 2, 768, 112, 0, 0, 384, 28]);
  });

  it('is caught where the frame is, whatever the shake or a ride moved it by', () => {
    const { art } = mirrored({ ...LEVEL, f: 50 });
    expect(art.drawnOnGlass[0].at[1]).toBe((rowAt(8) - 56) * 2 + 50);
  });

  it('is torn into strokes on the glass', () => {
    const { art } = mirrored(LEVEL);
    expect(art.drawnOnGlass.slice(1).every(({ name }) => name === 'mask')).toBe(true);
    expect(art.drawnOnGlass[1].blend).toBe('destination-out');
  });

  it('lies under the line in slices that swing aside by a pixel, the top ones still', () => {
    const slices = slicesOf(mirrored(LEVEL).context);
    expect(slices[0].y).toBe(rowAt(8) + 1);
    slices.slice(1).forEach(({ y }, i) => expect(y).toBe(slices[i].y + slices[i].height));

    const swings = slices.map(({ x }) => x - CAMERA);
    expect(swings.slice(0, 3)).toEqual([0, 0, 0]);
    expect(new Set(swings.slice(-6)).size).toBeGreaterThan(1);
    expect(Math.max(...swings.map(Math.abs))).toBe(1);
  });

  // a graphics chip minds every use of the caught picture: 14 of them cost a frame 6 ms
  it('is laid by three fills at the most, and leaves the context as it was', () => {
    for (const tick of [0, 17, 60, 143]) {
      const { context } = mirrored(LEVEL, RUN, tick);
      expect(context.drawn.length).toBeLessThanOrEqual(3);
      expect(context.drawn.every(({ name, alpha }) => name === 'glass' && alpha === 0.6)).toBe(
        true,
      );
      expect(context.globalAlpha).toBe(1);
    }
  });

  it('stops short by strokes where the water runs down on the screen, never on one line', () => {
    const slices = slicesOf(mirrored(LEVEL, { ...RUN, to: CAMERA + 200 }).context);
    const ends = slices.map(({ x, width }) => x + width);
    expect(new Set(ends).size).toBeGreaterThan(8);
    expect(Math.max(...ends)).toBeLessThanOrEqual(CAMERA + 201);
    expect(slices.every(({ width, from }) => width > 0 && from === 0)).toBe(true);
  });

  it('is not laid before the look of the water is known', () => {
    const context = sketchContext(LEVEL);
    layMirror(context, mirrored(LEVEL).mirror, { main: null, tick: 0 });
    expect(context.drawn).toEqual([]);
  });

  it('is nothing on a short step, or on a canvas that cannot say where it is', () => {
    expect(mirrored(LEVEL, { ...RUN, to: 1000 }).mirror).toBeNull();
    expect(mirrored(undefined, { ...RUN, from: 5000, to: 5400 }).mirror).toBeNull();
    expect(mirrored(7).mirror).toBeNull();
  });

  it('is caught every other tick, and at once when the camera or the water is another', () => {
    const art = floodArt();
    const caught = (tick, cameraX = CAMERA, run = RUN) => {
      const context = sketchContext({ ...LEVEL, e: -cameraX * 2 });
      catchMirror(context, [run], { art, tick, cameraX });

      return art.drawnOnGlass.filter(({ name }) => name === 'screen').length;
    };

    expect([caught(10), caught(11), caught(12), caught(13)]).toEqual([1, 1, 2, 2]);
    expect(caught(13, CAMERA + 100)).toBe(3);
    expect(caught(13, CAMERA + 100, { ...RUN, flood: {} })).toBe(4);
    expect(caught(3, CAMERA + 100)).toBe(5);
  });
});
