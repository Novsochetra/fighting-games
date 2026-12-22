import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { loadPaintedBackdrop } from '../../../src/render/scene/painted-backdrop.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';

// Bug: Sambor Prei Kuk asked for its breakables before the caves' shade (`propsInLight`) and for the
// terrace's front leaves to darken in an ultimate (`frontsDim`), but the backdrop was loaded without
// either, so in play the jars sank into the walls and the leaves hung bright over the dimmed fight
const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });
const loaders = { createImage: () => new FakeImage(), createCanvas, baseUrl: '' };
const loaded = (theme) => loadPaintedBackdrop(loaders, PAINTED_BACKDROPS[theme]);

describe("a road's own ways with light", () => {
  it('are kept as its backdrop loads', () => {
    const { propsInLight, zoneScenes } = loaded('samborPreiKuk');

    expect(propsInLight).toBe(true);
    expect(zoneScenes.byName.terrace.frontsDim).toBe(true);
    expect(zoneScenes.byName.dig.frontsDim).toBe(false);
  });

  it('are off on a road that asks for none', () => {
    const { propsInLight, zoneScenes } = loaded('phnomDa');

    expect(propsInLight).toBe(false);
    expect(Object.values(zoneScenes.byName).some(({ frontsDim }) => frontsDim)).toBe(false);
  });
});
