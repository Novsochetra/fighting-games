import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBreakingFloor } from '../../../../src/render/ride/fall.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const spot = { x: 100, width: 64, floor: 150 };
const ride = { time: 40, brace: 20 };
const colors = { shaft: '#111', wash: '#345', dust: '#cba', crack: '#234' };

function drawn(hole) {
  const { context, log } = createRecordingContext(null);
  drawBreakingFloor(createPainter(context), { spot, ride, kit: null, colors, hole });

  return log;
}

describe('the hole a floor leaves', () => {
  it('is a dark pit unless the fall has its own picture of it', () => {
    expect(drawn(null)).toContain('fillRect(100,150,64,66)');
  });

  const picture = { ready: true, image: { width: 80, recordingId: () => 'hole' } };

  it("draws the fall's own picture, its middle on the hole's and its top on the floor", () => {
    const log = drawn({ picture, rise: 0, alone: false });

    expect(log).toContain('drawImage(hole,92,150)');
    expect(log).not.toContain('fillRect(100,150,64,66)');
  });

  it('draws a picture that stands alone without the kit, its top `rise` over the floor', () => {
    const { context, log } = createRecordingContext(null);
    const kit = { recordingId: () => 'kit' };
    const hole = { picture, rise: 8, alone: true };
    drawBreakingFloor(createPainter(context), { spot, ride, kit, colors, hole });

    expect(log).toContain('drawImage(hole,92,142)');
    expect(log.some((call) => call.includes('kit'))).toBe(false);
  });
});

describe('a floor under a cover of its own', () => {
  const picture = { ready: true, image: { width: 80, recordingId: () => 'hole' } };
  const bracing = { time: 5, brace: 20 };

  function braced(hole) {
    const { context, log } = createRecordingContext(null);
    drawBreakingFloor(createPainter(context), { spot, ride: bracing, kit: null, colors, hole });

    return log;
  }

  it('shows its hole from the brace on, behind the cover, and none of its own cracks', () => {
    const log = braced({ picture, rise: 0, alone: true, covered: true });

    expect(log).toContain('drawImage(hole,92,150)');
    expect(log.some((entry) => entry.startsWith('fillRect('))).toBe(false);
  });

  // Bug: the pool under the gate of the Gallery Roofs was gone the tick the hero stood on the ridge, long
  // before anything broke
  it('keeps what is under it until it goes, for a hole that opens then, and lets that go in a few ticks', () => {
    const hole = { picture, rise: 0, alone: true, covered: true, opens: 8 };
    const shareAt = (time) => {
      let share = 0;
      const context = {
        globalAlpha: 1,
        fillRect: () => {},
        drawImage: () => (share = context.globalAlpha),
      };
      const look = { spot, ride: { time, brace: 20 }, kit: null, colors, hole };
      drawBreakingFloor(createPainter(context), look);

      return share;
    };

    expect([5, 19, 20, 22, 24, 28, 40].map(shareAt)).toEqual([0, 0, 0, 0.25, 0.5, 1, 1]);
  });

  it('cracks as ever without one', () => {
    const log = braced({ picture, rise: 0, alone: true, covered: false });

    expect(log).not.toContain('drawImage(hole,92,150)');
    expect(log.some((entry) => entry.startsWith('fillRect('))).toBe(true);
  });
});
