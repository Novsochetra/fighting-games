import { describe, expect, it } from 'vitest';
import { FX_SCALE, FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawWetLane } from '../../../../src/render/fx/false-naga-lane.js';
import { recordingPainter } from './fx-recorder.js';

const SHEETS = {
  images: { falseNagaPuddle: { recordingId: () => 'falseNagaPuddle' } },
  ready: { falseNagaPuddle: true },
  tints: new Map(),
};
const ROW = 136;
const TO_THE_LEFT = { from: 190, to: 20 };

function puddlesAt(progress, lane = TO_THE_LEFT) {
  const { painter, log } = recordingPainter();
  drawWetLane(painter, SHEETS, { lane, row: ROW, progress, tick: 0 });

  return log
    .filter((entry) => entry.startsWith('translate('))
    .map((entry) => parseFloat(entry.slice(10)));
}

describe('the wet stones before the slap of its tail', () => {
  it('are painted puddles from under its blades to where the wave will end, one after another', () => {
    const counts = [0.1, 0.4, 0.8].map((progress) => puddlesAt(progress).length);

    expect(counts[0]).toBeGreaterThan(0);
    expect(counts[1]).toBeGreaterThan(counts[0]);
    expect(counts[2]).toBe(4);
  });

  it('let the stone show between them', () => {
    const wide = FX_SPRITES.falseNagaPuddle.frameWidth * FX_SCALE;
    const spots = puddlesAt(1).toSorted((first, second) => first - second);

    for (const [i, spot] of spots.slice(1).entries()) {
      expect(spot - spots[i]).toBeGreaterThan(wide);
    }
  });

  it('run the way the wave will, and past neither end', () => {
    const spots = puddlesAt(1);

    expect(spots[0]).toBeGreaterThan(spots.at(-1));
    expect(Math.max(...spots)).toBeLessThan(TO_THE_LEFT.from);
    expect(Math.min(...spots)).toBeGreaterThan(TO_THE_LEFT.to);
  });

  it('are all there well before the blow', () => {
    expect(puddlesAt(0.75)).toHaveLength(puddlesAt(1).length);
  });
});
