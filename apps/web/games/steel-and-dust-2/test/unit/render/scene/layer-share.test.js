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

  // the road between two zones is 300 wide and their scenes meet on its middle, at 2550
  describe('beside a cut in the middle of the road (`cutFades`)', () => {
    const zones = [
      { left: 300, right: 1200 },
      { left: 1500, right: 2400 },
      { left: 2700, right: 3600 },
      { left: 3900, right: 4800 },
    ];
    const shareOf = (index, cut, cameraX) =>
      layerShare({ fade: true }, { mission: { zones }, index, zone: zones[index], cameraX, cut })
        .share;
    const before = { from: -Infinity, to: 2550, fades: true };
    const after = { from: 2550, to: Infinity, fades: true };

    it('fades in and out where the road goes on, and is whole up to the cut', () => {
      expect(shareOf(1, before, 700)).toBe(0);
      expect(shareOf(1, before, 1062)).toBeCloseTo(0.5);
      expect(shareOf(1, before, 2500)).toBe(1);
      expect(shareOf(2, after, 2100)).toBe(1);
      expect(shareOf(2, after, 3462)).toBeCloseTo(0.5);
    });

    it('is whole from its start to a cut that does not ask for it', () => {
      expect(shareOf(1, { from: -Infinity, to: 2550 }, 700)).toBe(1);
    });
  });

  it('comes in across its `fadeIn` stretch, and may give way again further on', () => {
    const curtain = { name: 'curtain', fadeIn: [100, 300], fadeOut: [500, 700] };

    expect(at(curtain, 60)).toEqual({ share: 0, veiled: true });
    expect(at(curtain, 200).share).toBeCloseTo(0.5);
    expect(at(curtain, 400).share).toBe(1);
    expect(at(curtain, 600).share).toBeCloseTo(0.5);
  });

  describe('in a zone with a cut behind it and none before it', () => {
    const next = { left: 2700, right: 4000 };
    const far = { name: 'far', fade: true };
    const share = (cameraX, { cut, exit } = {}) => {
      const own = { ...zone, exit };
      const mission = { zones: [{ left: 0, right: 700 }, own, next] };

      return layerShare(far, { mission, index: 1, zone: own, cameraX, cut }).share;
    };
    const behind = { from: 760, to: Infinity };

    it('is whole from the cut on, and gives way to the zone it is walked out into', () => {
      expect(share(600, { cut: behind })).toBe(1);
      expect(share(1500, { cut: behind })).toBe(1);
      expect(share(next.left, { cut: behind })).toBe(0);
    });

    it('stays whole where a ride takes it away, or a cut of its own', () => {
      expect(share(next.left, { cut: behind, exit: { kind: 'fall' } })).toBe(1);
      expect(share(next.left, { cut: { from: 760, to: 2500 } })).toBe(1);
    });
  });
});

describe('a layer of a scene cut where it starts and left open where it ends', () => {
  const zones = [
    { left: 0, right: 1000 },
    { left: 1100, right: 2100 },
    { left: 2200, right: 3200 },
  ];
  const cut = { from: 1050, to: Infinity };
  const shareAt = (fade, cameraX) =>
    layerShare({ fade }, { mission: { zones }, index: 1, zone: zones[1], cameraX, cut }).share;

  it('fades at that end, and stays whole at its cut', () => {
    expect(shareAt(true, 900)).toBe(1);
    expect(shareAt(true, 1500)).toBe(1);
    expect(shareAt(true, 2600)).toBe(0);
  });
});

describe('a layer of a zone cut at one end by a grained line', () => {
  const zones = [
    { left: 0, right: 1000 },
    { left: 1000, right: 2000 },
    { left: 2000, right: 3000 },
  ];
  const share = (cameraX, cut) =>
    layerShare({ fade: true }, { mission: { zones }, index: 1, zone: zones[1], cameraX, cut })
      .share;
  const grained = { from: 950, to: Infinity, grain: true };

  it('is whole up to the line and still fades at its open end', () => {
    expect(share(700, grained)).toBe(1);
    expect(share(1712, grained)).toBeCloseTo(0.5);
    expect(share(1808, grained)).toBeCloseTo(0);
  });
});
