import { describe, expect, it } from 'vitest';
import { LAKE_PROP_SETS } from '../../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { BREAKABLE_KINDS } from '../../../../src/data/lake-hazards.js';
import { COLORS } from '../../../../src/art/colors.js';
import { WOOD_BREAK_COLORS } from '../../../../src/art/lake-colors.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeProps, drawLakePropsOn } from '../../../../src/render/scene/lake-props.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));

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

const BANAN = MISSIONS.find((mission) => mission.lakeProps === 'phnomBanan');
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

  it('give the jars of a road that has several their looks in turn, each breaking as what it is', () => {
    const { file, frameWidth } = LAKE_SPRITES.pkBreakables;
    const missionIndex = MISSIONS.findIndex((mission) => mission.lakeProps === 'preahKhan');
    const looks = LAKE_PROP_SETS.preahKhan.wholes.jar;
    const xs = looks.map((_, i) => 40 + i * 30);
    const jars = [...xs, 300].map((x) => ({ x, y: 184, kind: 'jar', shake: 0 }));
    const framesOf = (breakables) =>
      record({ missionIndex, breakables })
        .filter((line) => line.startsWith(`drawImage(img(${file})`))
        .map((line) => Number(line.split(',')[1]) / frameWidth);

    const whole = framesOf(jars);
    const broken = framesOf(jars.map((jar) => ({ ...jar, broken: true })));

    expect(new Set(whole).size).toBe(looks.length);
    expect(whole.at(-1)).toBe(whole[0]);
    // a pot lies in its own clay, bowls as bowls, a gourd in its halves; only the two round pots leave one heap
    expect(new Set(broken).size).toBe(looks.length - 1);
    expect(broken.at(-1)).toBe(broken[0]);
    expect(whole[broken.indexOf(15)]).toBe(14);
  });

  it('draw planks that ask for a look of their road from its sheet', () => {
    const plank = { x: 100, y: 136, state: 'whole', time: 0, look: 'span' };
    const log = record({ missionIndex: BANAN.index, fallingPlanks: [plank] });

    expect(log.some((line) => line.startsWith('drawImage(img(pb-span.png)'))).toBe(true);
    expect(log.some((line) => line.startsWith('drawImage(img(pb-planks.png)'))).toBe(false);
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

  it("draw a stretch in its road's other look, one of stone from its left end, in pieces once it falls", () => {
    const name = LAKE_PROP_SETS.preahKhan.looks.slab;
    const { file, anchorX } = LAKE_SPRITES[name];
    const plank = { x: 200, y: 136, look: 'slab', time: 0, platform: { width: 48 } };
    Object.assign(LAKE_PROP_SETS.lake, { looks: { slab: name }, stones: ['slab'] });
    const [lying, falling] = ['whole', 'falling'].map((state) =>
      record({ fallingPlanks: [{ ...plank, state }] }),
    );
    delete LAKE_PROP_SETS.lake.looks;
    delete LAKE_PROP_SETS.lake.stones;

    const drawn = lying.filter((line) => line.startsWith(`drawImage(img(${file})`));
    expect(drawn.map((line) => Number(line.split(',')[5]))).toEqual([176 + 32 - anchorX]);
    expect(lying).toContain('clip()');
    expect(falling).toEqual([]);
  });

  it("draw a fence in its road's other look, shut, struck and down", () => {
    const name = LAKE_PROP_SETS.preahKhan.looks.gate;
    const file = LAKE_SPRITES[name].file;
    LAKE_PROP_SETS.lake.looks = { gate: name };
    const logs = [0, 1, 3].map((hits) =>
      record({ fences: [{ x: 160, y: 184, look: 'gate', hits, shake: 0 }] }),
    );
    delete LAKE_PROP_SETS.lake.looks;

    const frames = logs.map((log) => {
      const call = log.find((line) => line.startsWith(`drawImage(img(${file})`));

      return Number(call.split(',')[1]) / LAKE_SPRITES[name].frameWidth;
    });
    expect(frames).toEqual([0, 1, 2]);
    expect(logs.flat().some((line) => line.includes('img(fence.png)'))).toBe(false);
  });

  describe('draw a gate', () => {
    const { file, frameWidth, frames } = LAKE_SPRITES.pkGate;
    const missionIndex = MISSIONS.findIndex((mission) => mission.lakeProps === 'preahKhan');
    const { held, down } = LAKE_PROP_SETS.preahKhan.falls.gate;
    const gateFrameOf = (state, tickCount = 0) => {
      const fence = { x: 160, y: 184, look: 'gate', shake: 0, ...state };
      const log = record({ missionIndex, tickCount, fences: [fence] });
      const call = log.find((line) => line.startsWith(`drawImage(img(${file})`));

      return Number(call.split(',')[1]) / frameWidth;
    };

    // Bug: the second blow showed the picture of the first, so it seemed to do nothing.
    it('that is broken a little more by each blow', () => {
      expect([0, 1, 2].map((hits) => gateFrameOf({ hits }))).toEqual([0, 1, 2]);
    });

    it('that comes down frame by frame, and lies as it fell from then on', () => {
      const frameAt = (tick, fellAt) => gateFrameOf({ hits: 3, fellAt }, tick);

      expect([0, held - 1, held, held * 3].map((age) => frameAt(500 + age, 500))).toEqual([
        ...[down, down, down + 1, down + 3],
      ]);
      expect(frameAt(5000, 500)).toBe(frames - 1);
      expect(frameAt(5000)).toBe(frames - 1);
    });
  });

  it('let planks that crack shed grit, and never blink red', () => {
    const plank = { x: 100, y: 104, state: 'shaking', time: 30, look: 'cliff' };
    const terrain = BANAN.terrain;
    const log = record({ missionIndex: BANAN.index, terrain, fallingPlanks: [plank] });
    const grit = WOOD_BREAK_COLORS.grit.map((color) => `fillStyle=${color}`);

    expect(log.some((line) => line.startsWith('drawImage(img(pb-cliff-planks.png)'))).toBe(true);
    expect(log).toEqual(expect.arrayContaining(grit));
    expect(log).not.toContain(`fillStyle=${COLORS.red}`);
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
