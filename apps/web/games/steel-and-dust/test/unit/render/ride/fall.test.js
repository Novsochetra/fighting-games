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
