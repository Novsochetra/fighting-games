import { describe, expect, it } from 'vitest';
import { layerShare } from '../../../../src/render/scene/layer-share.js';

const zone = { left: 1000, right: 2400 };
const at = (layer, offset) =>
  layerShare(layer, { mission: { zones: [zone] }, index: 0, zone, cameraX: zone.left + offset });

describe("a layer's share of the picture", () => {
  it('stays whole and unveiled without a fade of its own', () => {
    expect(at({ name: 'far' }, 500)).toEqual({ share: 1, veiled: false });
  });

  it('gives way across its `fadeOut` stretch of the zone', () => {
    const pyramid = { name: 'pyramid', fadeOut: [800, 940] };

    expect(at(pyramid, 700)).toEqual({ share: 1, veiled: true });
    expect(at(pyramid, 870).share).toBeCloseTo(0.5);
    expect(at(pyramid, 960).share).toBe(0);
  });

  it('comes in across its `fadeIn` stretch, and may give way again further on', () => {
    const curtain = { name: 'curtain', fadeIn: [100, 300], fadeOut: [500, 700] };

    expect(at(curtain, 60)).toEqual({ share: 0, veiled: true });
    expect(at(curtain, 200).share).toBeCloseTo(0.5);
    expect(at(curtain, 400).share).toBe(1);
    expect(at(curtain, 600).share).toBeCloseTo(0.5);
  });
});
