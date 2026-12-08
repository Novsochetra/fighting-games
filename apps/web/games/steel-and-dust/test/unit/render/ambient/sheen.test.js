import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSheen } from '../../../../src/render/scene/ambient/sheen.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

describe('wet paving', () => {
  it('shines along the walk line', () => {
    const { context, log } = createRecordingContext(null);
    drawSheen(createPainter(context), { effect: { y: 168, height: 2 }, colors: { rain: '#ccc' } });

    expect(log).toContain('fillRect(0,168,384,2)');
  });
});
