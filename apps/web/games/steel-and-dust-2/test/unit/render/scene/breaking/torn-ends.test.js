import { describe, expect, it } from 'vitest';
import { LAKE_PROP_SETS } from '../../../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../../../src/data/missions/index.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { tornFrame } from '../../../../../src/render/scene/breaking/torn-ends.js';
import { drawLakeProps } from '../../../../../src/render/scene/lake-props.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const { torn } = LAKE_PROP_SETS.preahKhan;
const roadOf = (lakeProps) => MISSIONS.findIndex((mission) => mission.lakeProps === lakeProps);

function drawnOn(lakeProps, plank) {
  const { context, log } = createRecordingContext(null);
  const planks = [{ x: 200, y: 112, time: 0, platform: { width: 64 }, ...plank }];
  const terrain = {};
  const game = { missionIndex: roadOf(lakeProps), tickCount: 100, terrain, breakables: [] };
  drawLakeProps(createPainter(context), {
    game: { ...game, fences: [], fallingPlanks: planks },
    sheets,
    cameraX: 0,
  });

  return log.filter((line) => line.startsWith('drawImage(')).map((line) => line.slice(14, -1));
}

describe('what hangs from the ends of a bridge whose planks fell', () => {
  it('whips down as they go, then sways for good, to and fro', () => {
    expect([0, 5, 10].map(tornFrame)).toEqual([0, 1, 2]);

    const swaying = Array.from({ length: 400 }, (_, i) => tornFrame(i + 60));
    expect(new Set(swaying)).toEqual(new Set([3, 4, 5, 6]));
    expect(swaying.at(0)).not.toBe(swaying.at(30));
  });

  it('is there from the tick they break, and stays once they are gone', () => {
    const { file } = LAKE_SPRITES[torn];
    const isTorn = (plank) => drawnOn('preahKhan', plank).some((line) => line.includes(file));

    expect(isTorn({ state: 'whole' })).toBe(false);
    expect(isTorn({ state: 'shaking' })).toBe(false);
    expect(isTorn({ state: 'falling', fellAt: 99 })).toBe(true);
    expect(isTorn({ state: 'gone', fellAt: 20 })).toBe(true);
  });

  it('hangs from no roof of stone, and on no road without a picture of it', () => {
    expect(drawnOn('preahKhan', { state: 'gone', fellAt: 20, look: 'slab' })).toEqual([]);
    expect(drawnOn('kulen', { state: 'gone', fellAt: 20 })).toEqual([]);
  });
});
