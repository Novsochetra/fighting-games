import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { drawLakeFrame, loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));

describe('a lake sprite', () => {
  it('loads every strip', () => {
    expect(Object.keys(sheets.ready).sort()).toEqual(Object.keys(LAKE_SPRITES).sort());
  });

  it('draws the frame asked for with its anchor on the spot', () => {
    const { context, log } = createRecordingContext(null);
    const { frameWidth, frameHeight, anchorX, anchorY } = LAKE_SPRITES.blast;
    drawLakeFrame(context, sheets, { name: 'blast', frame: 2, x: 100, y: 50 });

    expect(log).toContain(
      `drawImage(img(blast.png),${2 * frameWidth},0,${frameWidth},${frameHeight},${100 - anchorX},${50 - anchorY},${frameWidth},${frameHeight})`,
    );
  });

  it('draws a sheet of a finer density as large on the road as the coarse ones', () => {
    const { context, log } = createRecordingContext(null);
    drawLakeFrame(context, sheets, { name: 'kulenFence', frame: 1, x: 100, y: 50 });

    expect(log).toContain('drawImage(img(kulen-fence.png),80,0,80,84,80,9,40,42)');
  });
});

describe('a lake sprite turned to face left', () => {
  it('keeps its anchor on the same spot, mirrored', () => {
    const { context, log } = createRecordingContext(null);
    const { frameWidth, anchorX, anchorY } = LAKE_SPRITES.gyro;
    drawLakeFrame(context, sheets, { name: 'gyro', frame: 1, x: 100, y: 50, facing: -1 });
    const left = 100 - (frameWidth - 1 - anchorX);

    expect(log).toContain(`translate(${left + frameWidth},${50 - anchorY})`);
    expect(log).toContain('scale(-1,1)');
  });
});
