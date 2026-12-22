import { describe, expect, it } from 'vitest';
import { drawFlow, flowFrame } from '../../../../src/render/scene/layer-flows.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const FLOW = { ready: true, x: 282, y: 53, frames: 6, period: 6 };
const image = { width: 264, height: 160, recordingId: () => 'img(climb-falls.png)' };

function drawn(tick, flow = { ...FLOW, image }) {
  const { context, log } = createRecordingContext(null);
  drawFlow(context, flow, { x: 10, y: -8, tick });

  return log;
}

describe('water pouring over a layer', () => {
  it('plays its frames one after another, a period of ticks each, round and round', () => {
    const frames = Array.from({ length: 13 }, (_, i) => flowFrame(FLOW, i * FLOW.period));

    expect(frames).toEqual([0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 0]);
    expect(flowFrame(FLOW, FLOW.period - 1)).toBe(0);
  });

  it("lays the frame over the layer's own paint at its place, moved as the layer is", () => {
    expect(drawn(2 * FLOW.period)).toEqual([
      'drawImage(img(climb-falls.png),88,0,44,160,292,45,44,160)',
    ]);
  });

  it('draws nothing until its sheet has loaded', () => {
    expect(drawn(0, { ...FLOW, ready: false, image })).toEqual([]);
    expect(drawn(0, null)).toEqual([]);
  });
});
