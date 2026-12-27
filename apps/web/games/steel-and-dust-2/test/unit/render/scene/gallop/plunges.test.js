import { describe, expect, it } from 'vitest';
import { PLUNGE } from '../../../../../src/data/gallop-plunges.js';
import { drawPlungeFoam, drawPlunges } from '../../../../../src/render/scene/gallop/plunges.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const raft = { x: 1000, y: 184, width: 192 };
const always = () => true;

function drawnAt(x, draw) {
  const { context, log } = createRecordingContext(null);
  const gallop = { plunges: [{ x, y: 196, time: 12 }] };
  draw({ context }, { gallop, raft, sheets }, always);

  return log;
}

const pictures = (log) => log.filter((call) => call.startsWith('drawImage')).length;

describe('the splash of one gone in off the raft', () => {
  it('stands behind the hulls, all of it', () => {
    expect(pictures(drawnAt(raft.x + 90, drawPlunges))).toBeGreaterThan(0);
  });

  it('lays no water over the raft, nor just off its ends', () => {
    for (const x of [raft.x - PLUNGE.clear, raft.x + 90, raft.x + raft.width + PLUNGE.clear]) {
      expect(drawnAt(x, drawPlungeFoam)).toEqual([]);
    }
  });

  it('has only its low foam before what is there once it is well astern', () => {
    const log = drawnAt(raft.x - PLUNGE.clear - 20, drawPlungeFoam);
    const [, top] = log.find((call) => call.startsWith('rect(')).match(/,(\d+),/);

    expect(pictures(log)).toBeGreaterThan(0);
    expect(Number(top)).toBeGreaterThan(raft.y);
  });
});
