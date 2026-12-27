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

  // `made` holds what is drawn on each canvas of the page, in the order they are made
  function pageScreen() {
    const made = [];
    const createElement = () => {
      const { context, log } = createRecordingContext(null);
      made.push(log);

      return { getContext: () => context };
    };
    const screen = { ownerDocument: { createElement }, width: 768, height: 432 };

    return { ...createRecordingContext(screen), made };
  }

  it('is not laid on the screen of a page while it has nothing on it', () => {
    const { context, log } = pageScreen();
    const laid = (isEmpty) => {
      log.length = 0;
      insideCut(context, { cut, cameraX: 900, isEmpty }, () => {});

      return log.filter((call) => call.startsWith('drawImage(')).length;
    };

    expect(laid(true)).toBe(0);
    expect(laid(false)).toBe(1);
  });

  // Bug: the fade was a new gradient over the whole screen for each plane of the air, and a frame at the joins of
  // Preah Khan's zones took fifteen times as long as any other
  it('takes out the band of each soft edge alone, by a strip made once', () => {
    const { context, made } = pageScreen();
    const wide = { from: 1000, to: 1200, blendFrom: 124, blendTo: 62 };
    const frame = (cameraX) => insideCut(context, { cut: wide, cameraX }, () => {});
    [900, 901, 902].forEach(frame);
    const [scratch, ...strips] = made;
    const bands = scratch.filter((call) => call.startsWith('drawImage('));

    expect(strips).toHaveLength(2);
    expect(bands).toHaveLength(6);
    expect(bands[0]).toMatch(/,38,0,124,\d+\)/);
    expect(bands[1]).toMatch(/,269,0,62,\d+\)/);
    expect(scratch.some((call) => call.startsWith('createLinearGradient('))).toBe(false);
  });
});
