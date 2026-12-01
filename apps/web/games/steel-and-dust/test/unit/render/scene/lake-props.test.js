import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { BREAKABLE_KINDS } from '../../../../src/data/lake-hazards.js';
import { COLORS } from '../../../../src/art/colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeProps } from '../../../../src/render/scene/lake-props.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

function record(props) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount: 0, breakables: [], fences: [], fallingPlanks: [], ...props };
  drawLakeProps(createPainter(context), { game, sheets, cameraX: 0 });

  return log;
}

const frameOf = (log, file) => {
  const call = log.find((line) => line.startsWith(`drawImage(img(${file})`));

  return call
    ? Number(call.split(',')[1]) / LAKE_SPRITES[file.replace('.png', '')].frameWidth
    : null;
};

describe('the lake props drawn on the road', () => {
  it('draw a breakable whole, then broken', () => {
    const thing = { x: 100, y: 184, kind: 'barrel', broken: false, shake: 0 };

    expect(frameOf(record({ breakables: [thing] }), 'breakables.png')).toBe(
      BREAKABLE_KINDS.barrel.frame,
    );
    thing.broken = true;
    expect(frameOf(record({ breakables: [thing] }), 'breakables.png')).toBe(
      BREAKABLE_KINDS.barrel.frame + 1,
    );
  });

  it('draw the fence whole, half broken after a blow, and as stumps once broken', () => {
    const fence = { x: 100, y: 184, hits: 0, shake: 0 };
    const frames = [0, 1, 2, 3].map((hits) =>
      frameOf(record({ fences: [{ ...fence, hits }] }), 'fence.png'),
    );

    expect(frames).toEqual([0, 1, 1, 2]);
  });

  it('draw the planks cracked and blinking red while they shake, and nothing once gone', () => {
    const plank = { x: 100, y: 184, state: 'shaking', time: 10 };
    const log = record({ fallingPlanks: [plank] });

    expect(frameOf(log, 'planks.png')).toBe(1);
    expect(log).toContain(`fillStyle=${COLORS.red}`);
    expect(record({ fallingPlanks: [{ ...plank, state: 'gone' }] })).toEqual([]);
  });
});
