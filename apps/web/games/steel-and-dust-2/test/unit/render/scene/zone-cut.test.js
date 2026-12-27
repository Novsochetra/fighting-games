import { describe, expect, it } from 'vitest';
import { insideCut, layerCut, zoneCut } from '../../../../src/render/scene/zone-cut.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const mission = {
  zones: [
    { left: 300, scene: 'road' },
    { left: 1560, scene: 'moat' },
    { left: 3000, scene: 'tiers' },
  ],
};
const zoneScenes = { byName: { road: { cutAt: 1004 }, moat: {}, tiers: {} } };

describe("a zone's scene cut on a line instead of fading", () => {
  it('ends the zone on its line and starts the next on it; the rest fade as ever', () => {
    expect(zoneCut(mission, zoneScenes, 0)).toEqual({ from: -Infinity, to: 1304 });
    expect(zoneCut(mission, zoneScenes, 1)).toEqual({ from: 1304, to: Infinity });
    expect(zoneCut(mission, zoneScenes, 2)).toBeNull();
  });

  it('keeps a cut scene that asks for it (`cutOwnStart`) to its own stretch, the zone before uncut', () => {
    const reached = {
      zones: [
        { left: 300, right: 1452, scene: 'yard' },
        { left: 1752, right: 2520, scene: 'terrace' },
      ],
    };
    const scenes = { byName: { yard: {}, terrace: { cutAt: 724, cutOwnStart: true } } };
    const ownOff = { byName: { yard: {}, terrace: { cutAt: 724 } } };

    expect(zoneCut(reached, scenes, 1)).toEqual({ from: 1602, to: 2476 });
    expect(zoneCut(reached, ownOff, 1)).toEqual({ from: -Infinity, to: 2476 });
  });

  it('has both scenes that meet on it fade at their other ends where it says so (`cutFades`)', () => {
    const scenes = { byName: { road: { cutAt: 1004, cutFades: true }, moat: {}, tiers: {} } };

    expect(zoneCut(mission, scenes, 0)).toEqual({ from: -Infinity, to: 1304, fades: true });
    expect(zoneCut(mission, scenes, 1)).toEqual({ from: 1304, to: Infinity, fades: true });
    expect(zoneCut(mission, scenes, 2)).toBeNull();
  });

  it('ends a scene that asks for it (`cutOwnEnd`) with its own stretch, the zone after uncut', () => {
    const ridden = {
      zones: [
        { left: 300, right: 1452, scene: 'rim' },
        { left: 1752, right: 2520, scene: 'ruin' },
        { left: 2820, right: 3780, scene: 'cellar' },
      ],
    };
    const ruin = { cutOwnEnd: true };
    const scenes = { byName: { rim: { cutAt: 1304 }, ruin, cellar: {} } };
    const ownOff = { byName: { rim: { cutAt: 1304 }, ruin: {}, cellar: {} } };

    expect(zoneCut(ridden, scenes, 1)).toEqual({ from: 1604, to: 2670 });
    expect(zoneCut(ridden, scenes, 2)).toBeNull();
    expect(zoneCut(ridden, ownOff, 1)).toEqual({ from: 1604, to: Infinity });
  });

  it('draws inside the cut only, and nothing where it is off the screen', () => {
    const { context, log } = createRecordingContext(null);
    let drawn = 0;
    insideCut(context, { cut: { from: 1304, to: Infinity }, cameraX: 1200 }, () => drawn++);
    insideCut(context, { cut: { from: -Infinity, to: 1100 }, cameraX: 1200 }, () => drawn++);

    expect(drawn).toBe(1);
    expect(log).toContain('rect(104,0,280,216)');
  });

  it('gives way pixel by pixel where the scene asks for it, for the zones on both sides', () => {
    const grained = { byName: { road: { cutAt: 1004, cutBlend: 90, cutGrain: true }, moat: {} } };

    expect(zoneCut(mission, grained, 0)).toMatchObject({ to: 1304, blendTo: 90, grain: true });
    expect(zoneCut(mission, grained, 1)).toMatchObject({ from: 1304, blendFrom: 90, grain: true });
  });

  // the column a whole mask left half covered stood in the galleries' storm as an upright hairline
  it('starts and ends a grained edge on whole columns, as its mask does, wherever the camera is', () => {
    const { context, log } = createRecordingContext(null);
    const edges = { from: 1000, to: 1400, blendFrom: 90, blendTo: 60, grain: true };
    insideCut(context, { cut: { ...edges, blendFrom: 0, blendTo: 0 }, cameraX: 999.6 }, () => {});
    insideCut(context, { cut: { ...edges, to: Infinity }, cameraX: 700.3 }, () => {});
    const rects = log.filter((call) => call.startsWith('rect('));

    expect(rects.length).toBeGreaterThan(1);
    expect(rects.every((call) => !call.includes('.'))).toBe(true);
  });

  it('leaves whole what stands on the line, and what already shows from the zone before it', () => {
    const own = { mission, zoneScenes, index: 1 };

    expect(layerCut({ uncut: true }, own)).toBeNull();
    expect(layerCut({ uncut: 'start' }, own)).toMatchObject({ from: -Infinity, to: Infinity });
    expect(layerCut({}, own)).toEqual({ from: 1304, to: Infinity });
  });

  it('lets what shows on into the next zone start on its own line only', () => {
    const scenes = { byName: { road: { cutAt: 1004 }, moat: { cutAt: 900 }, tiers: {} } };
    const own = { mission, zoneScenes: scenes, index: 1 };

    expect(layerCut({ uncut: 'end' }, own)).toMatchObject({ from: 1304, to: Infinity });
    expect(layerCut({}, own)).toMatchObject({ from: 1304, to: 2460 });
  });

  it('ends a layer hard on a line of its own, in a cut scene or not', () => {
    const wall = { endsAt: 700 };

    expect(layerCut(wall, { mission, zoneScenes, index: 1 })).toMatchObject({
      from: 1304,
      to: 2260,
    });
    expect(layerCut(wall, { mission, zoneScenes, index: 2 })).toMatchObject({
      from: -Infinity,
      to: 3700,
    });
  });
});
