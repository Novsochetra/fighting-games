import { describe, expect, it } from 'vitest';
import { scratchOf, shownAt } from '../../../../src/render/scene/soft-cut.js';
import { insideCut } from '../../../../src/render/scene/zone-cut.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

describe('a scene with soft edges', () => {
  const cut = { from: 1000, to: 2000, blendFrom: 100, blendTo: 60 };

  it('shows none of itself past its soft edges and all of it between them', () => {
    const shown = (x) => shownAt(x, { cut, cameraX: 0 });

    expect(shown(940)).toBe(0);
    expect(shown(1000)).toBeCloseTo(0.5);
    expect(shown(1050)).toBe(1);
    expect(shown(1500)).toBe(1);
    expect(shown(2000)).toBeCloseTo(0.5);
    expect(shown(2040)).toBe(0);
  });

  it('is drawn straight on the screen, in a dither, where there is no page to fade it on', () => {
    const { context, log } = createRecordingContext(null);
    let target = null;

    insideCut(context, { cut, cameraX: 900 }, (drawnOn) => (target = drawnOn));

    expect(scratchOf(context)).toBeNull();
    expect(target).toBe(context);
    expect(log.some((call) => call.startsWith('createLinearGradient('))).toBe(false);
  });
});
