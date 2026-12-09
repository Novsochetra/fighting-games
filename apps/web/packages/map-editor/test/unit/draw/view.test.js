import { describe, expect, it } from 'vitest';
import { fitView, panBy, toScreen, toWorld, zoomAt } from '../../../src/draw/view.js';
import { KIT } from '../../support/test-map.js';

describe('the view of the map', () => {
  const view = { x: 100, y: -20, zoom: 2 };

  it('turns world spots into canvas spots and back', () => {
    expect(toScreen(view, [150, 30])).toEqual([100, 100]);
    expect(toWorld(view, [100, 100])).toEqual([150, 30]);
  });

  it('pans with the pointer, and zooms keeping the spot under it', () => {
    expect(panBy(view, [20, 10])).toEqual({ x: 90, y: -25, zoom: 2 });

    const zoomed = zoomAt(view, [100, 100], 2);
    expect(zoomed.zoom).toBe(4);
    expect(toWorld(zoomed, [100, 100])).toEqual([150, 30]);
    expect(zoomAt(view, [0, 0], 100).zoom).toBe(8);
  });

  it('opens on a few screens of the road from its left end, the world in the middle', () => {
    const fitted = fitView(KIT, { width: 1600, height: 800 });

    expect(fitted.zoom).toBe(2);
    expect(fitted.x).toBe(0);
    expect(toScreen(fitted, [0, KIT.world.height / 2])[1]).toBe(400);
  });
});
