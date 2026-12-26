import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../../src/config.js';
import { fxLength } from '../../../../src/data/fx-sprites.js';
import { drawBlowBursts, drawSweeps } from '../../../../src/render/fighters/sweeps.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
import { createRecordingContext, RecordingCanvas } from '../../../support/recording-canvas.js';

const NAMES = ['bokatorSweep', 'bokatorBurst'];
const sheets = {
  ready: Object.fromEntries(NAMES.map((name) => [name, true])),
  images: Object.fromEntries(NAMES.map((name) => [name, { recordingId: () => name }])),
  tints: createTintCache(() => new RecordingCanvas()),
};

function drawn(draw) {
  const { context, log } = createRecordingContext();
  draw({ context });

  return log;
}

const sweep = { sprite: 'bokatorSweep', x: 10.3, y: 20.4, facing: 1, time: 4, turned: false };

describe('drawSweeps', () => {
  it('turns one over for a blow that comes down', () => {
    const turned = drawn((painter) => drawSweeps(painter, sheets, [{ ...sweep, turned: true }]));
    expect(turned).toContain('scale(1,-1)');
    expect(drawn((painter) => drawSweeps(painter, sheets, [sweep]))).toContain('scale(1,1)');
  });

  // between two screen pixels its edges are smoothed
  it('stands on whole screen pixels', () => {
    const log = drawn((painter) => drawSweeps(painter, sheets, [sweep]));
    const [x, y] = log.find((call) => call.startsWith('translate')).match(/[\d.]+/g);
    expect((x * RENDER_SCALE) % 1).toBe(0);
    expect((y * RENDER_SCALE) % 1).toBe(0);
  });
});

describe('drawBlowBursts', () => {
  it('draws one until its strip is over', () => {
    const bursts = [{ sprite: 'bokatorBurst', x: 0, y: 0, facing: -1, born: 100 }];
    const at = (tickCount) =>
      drawn((painter) => drawBlowBursts(painter, sheets, { bursts, tickCount }));
    expect(at(100).some((call) => call.startsWith('drawImage(bokatorBurst'))).toBe(true);
    expect(at(100 + fxLength('bokatorBurst'))).toEqual([]);
  });
});
