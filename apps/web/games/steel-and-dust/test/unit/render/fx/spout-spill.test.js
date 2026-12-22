import { describe, expect, it } from 'vitest';
import { drawSpill } from '../../../../src/render/fx/spout-spill.js';
import { boundsOf, drawnRects, offGrid, recordingPainter } from './fx-recorder.js';

const PAVING = 152;

function spilt(time) {
  const { painter, log } = recordingPainter();
  drawSpill(painter, { x: 100, y: PAVING, time });

  return drawnRects(log);
}

describe("what a spout from the water at the road's back throws over it", () => {
  it('lands on the paving a moment after it bursts, and runs down over the kerb', () => {
    expect(spilt(2)).toEqual([]);

    const landed = boundsOf(spilt(8));
    expect(landed.top).toBe(PAVING - 1);
    expect(landed.bottom).toBeLessThanOrEqual(PAVING + 4);

    const running = spilt(28);
    expect(offGrid(running)).toEqual([]);
    expect(boundsOf(running).bottom).toBeGreaterThan(PAVING + 8);
  });

  it('dries again', () => {
    expect(spilt(44).length).toBeLessThan(spilt(20).length);
    expect(spilt(60)).toEqual([]);
  });
});
