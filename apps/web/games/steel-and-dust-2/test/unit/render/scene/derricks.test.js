import { describe, expect, it } from 'vitest';
import { DERRICK_ROPE } from '../../../../src/art/derrick-colors.js';
import { DERRICK } from '../../../../src/data/derricks.js';
import { createPainter } from '../../../../src/render/painter.js';
import {
  drawDerrickShadows,
  drawDerricks,
  hangingBlock,
  shadowShare,
} from '../../../../src/render/scene/derricks.js';
import { createDerricks } from '../../../../src/sim/hazards/derrick-swing.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnRects } from '../ambient/ambient-recorder.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const PLACE = { x: 200, y: 40, length: 140, reach: 70, beat: 200, side: 1, zone: 0, wave: 0 };
const swinging = (time) => ({
  ...createDerricks([PLACE])[0],
  state: 'swinging',
  swing: 1,
  time,
});
const terrain = { heights: null, platforms: [] };

const rectsOf = (draw, derrick, cameraX = 0) => {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), { game: { derricks: [derrick], terrain }, sprites: null, cameraX });

  return drawnRects(log);
};

describe("the derrick's block", () => {
  it('hangs on an unbroken rope from its pulley, wherever it swings', () => {
    for (const time of [0, 30, 50, 150]) {
      const derrick = swinging(time);
      const { x, y } = hangingBlock(derrick);
      const top = y - DERRICK.height - DERRICK.sling;
      const rope = rectsOf(drawDerricks, derrick).filter(
        ({ color, width, y: row }) => color === DERRICK_ROPE.body && width === 2 && row < top,
      );
      const ends = rope.flatMap((rect) => [rect.y, rect.y + rect.height - 1]);
      const rows = new Set(ends.filter((row) => row < top));

      expect(rows.size, `at ${time}`).toBe(top - PLACE.y);
      expect(Math.abs(rope[0].x - PLACE.x)).toBeLessThanOrEqual(1);
      expect(Math.abs(rope.at(-1).x - x)).toBeLessThanOrEqual(3);
    }
  });

  it('is the picture its zone names, its foot where the block strikes', () => {
    const recorder = pictureRecorder();
    const sprites = picturesOf({ 'dress/derrick-block': [26, 48] });
    const derrick = { ...swinging(50), art: 'dress/derrick-block' };
    const game = { derricks: [derrick] };
    drawDerricks(recorder.painter, { game, sprites, cameraX: 0 });
    const { x, y } = hangingBlock(derrick);

    expect(recorder.drawn).toHaveLength(1);
    expect(recorder.drawn[0]).toMatchObject({ x: x - 13, y: y - 48, blend: 'source-over' });
  });

  it('stirs a little on its rope while it waits, and no more once it is loosed', () => {
    const [waiting] = createDerricks([PLACE]);
    const ticks = Array.from({ length: 300 }, (_, tick) => tick);
    const places = new Set(ticks.map((tick) => hangingBlock(waiting, tick).x));

    expect([...places].sort()).toEqual([198, 199, 200, 201, 202]);
    expect(hangingBlock(swinging(0), 70).x).toBe(200);
  });

  it('shakes on its rope before it is let go', () => {
    const at = (time) => hangingBlock({ ...swinging(time), state: 'loosed' }).x;

    expect(new Set([0, 1, 2, 3].map(at))).toEqual(new Set([199, 201]));
  });

  it('throws a shadow that grows as it comes low', () => {
    const widest = (time) =>
      Math.max(...rectsOf(drawDerrickShadows, swinging(time)).map(({ width }) => width));

    expect(widest(0)).toBeGreaterThan(widest(50));
    expect(shadowShare(184, 184)).toBe(1);
    expect(shadowShare(184, 100)).toBe(0);
  });

  it('is not drawn off the screen', () => {
    expect(rectsOf(drawDerricks, swinging(0), 900)).toEqual([]);
  });
});
