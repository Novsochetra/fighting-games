import { describe, expect, it } from 'vitest';
import { LAKE_PROP_SETS, LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { BREAKABLE_KINDS } from '../../../../src/data/lake-hazards.js';
import { COLORS } from '../../../../src/art/colors.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeProps, drawLakePropsOn } from '../../../../src/render/scene/lake-props.js';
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

const KULEN = MISSIONS.find((mission) => mission.lakeProps === 'kulen');
const kulenFrameOf = (log, role) => {
  const name = LAKE_PROP_SETS.kulen[role];
  const file = LAKE_SPRITES[name].file;
  const call = log.find((line) => line.startsWith(`drawImage(img(${file})`));

  return call ? Number(call.split(',')[1]) / LAKE_SPRITES[name].frameWidth : null;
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

  it('draw planks of their own length from the same boards, cut or laid side by side', () => {
    const plank = (width) => ({ x: 200, y: 136, state: 'whole', time: 0, platform: { width } });
    const boards = (width) => {
      const log = record({ fallingPlanks: [plank(width)] });
      const count = log.filter((line) => line.startsWith('drawImage(img(planks.png)')).length;

      return [count, log.some((line) => line.startsWith('clip'))];
    };

    expect([64, 32, 96].map(boards)).toEqual([
      [1, false],
      [1, true],
      [2, true],
    ]);
  });

  it("draw Phnom Kulen's obstacles from its own sheets, never the lake's", () => {
    const sack = { x: 100, y: 184, kind: 'sack', broken: false, shake: 0 };
    const kulen = (props) => record({ missionIndex: KULEN.index, ...props });
    const log = kulen({
      breakables: [sack],
      fences: [{ x: 160, y: 184, hits: 0, shake: 0 }],
      fallingPlanks: [{ x: 230, y: 184, state: 'whole', time: 0 }],
    });

    expect(kulenFrameOf(log, 'breakables')).toBe(BREAKABLE_KINDS.sack.frame);
    expect(kulenFrameOf(log, 'fence')).toBe(0);
    expect(kulenFrameOf(log, 'planks')).toBe(0);
    expect(log.some((line) => /img\((breakables|fence|planks)\.png\)/.test(line))).toBe(false);

    sack.broken = true;
    expect(kulenFrameOf(kulen({ breakables: [sack] }), 'breakables')).toBe(
      BREAKABLE_KINDS.sack.frame + 1,
    );
  });

  it('stand under the zones’ light, or before it in a mission that asks', () => {
    const planesOf = (backdrop) =>
      ['road', 'light'].filter((plane) => {
        const { context, log } = createRecordingContext(null);
        const breakables = [{ x: 60, y: 184, kind: 'jar', broken: false, shake: 0 }];
        const game = { tickCount: 0, breakables, fences: [], fallingPlanks: [] };
        const scene = { game, view: { lakeSheets: sheets }, backdrop, cameraX: 0 };
        drawLakePropsOn(plane, createPainter(context), scene);

        return log.some((call) => call.startsWith('drawImage('));
      });

    expect(planesOf(undefined)).toEqual(['road']);
    expect(planesOf({ propsInLight: true })).toEqual(['light']);
  });
});
