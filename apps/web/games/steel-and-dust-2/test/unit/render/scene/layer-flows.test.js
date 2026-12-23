import { describe, expect, it } from 'vitest';
import { drawFlow, flowFrame, grownFrame } from '../../../../src/render/scene/layer-flows.js';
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

  it('grows with the way the camera has come, whatever the clock says', () => {
    const tower = { frames: 6, rows: 2, along: [40, 240] };

    expect([-300, 40, 80, 139, 240, 400].map((at) => grownFrame(tower, at))).toEqual([
      0, 0, 1, 2, 5, 5,
    ]);
  });

  it('finds a frame in the rows of a long sheet', () => {
    const { context, log } = createRecordingContext(null);
    const tower = { ready: true, x: 5, y: 7, frames: 6, rows: 2, along: [0, 100], image };
    drawFlow(context, tower, { x: 0, y: 0, tick: 999, cameraX: 80 });

    expect(log).toEqual(['drawImage(img(climb-falls.png),88,80,88,80,5,7,88,80)']);
  });

  it('draws nothing until its sheet has loaded', () => {
    expect(drawn(0, { ...FLOW, ready: false, image })).toEqual([]);
    expect(drawn(0, null)).toEqual([]);
  });
});
