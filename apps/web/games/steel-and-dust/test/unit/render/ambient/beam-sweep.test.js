import { describe, expect, it } from 'vitest';
import { beamReach, drawBeamSweep } from '../../../../src/render/scene/ambient/beam-sweep.js';

const BEAM = { sprite: 'beam', x: 200, y: 40, period: 400, alpha: 0.8 };

function drawAt(tick) {
  const calls = [];
  const context = {
    save: () => {},
    restore: () => {},
    translate: (...args) => calls.push(['translate', ...args]),
    scale: (...args) => calls.push(['scale', ...args]),
    drawImage: () => calls.push(['draw', context.globalAlpha, context.globalCompositeOperation]),
  };
  const sprites = { beam: { ready: true, image: { width: 165, height: 35 } } };

  drawBeamSweep({ context }, { effect: BEAM, tick, cameraX: 0, sprites });

  return calls;
}

describe("the lighthouse's turning beam", () => {
  it('reaches right, folds away, reaches left and comes back once a period', () => {
    expect(beamReach(BEAM, 0)).toBeCloseTo(1);
    expect(beamReach(BEAM, 100)).toBeCloseTo(0);
    expect(beamReach(BEAM, 200)).toBeCloseTo(-1);
    expect(beamReach(BEAM, 400)).toBeCloseTo(1);
  });

  it('is added onto the picture from its apex on the lamp, brightest when long', () => {
    const calls = drawAt(0);

    expect(calls[0]).toEqual(['translate', 200, 40]);
    expect(calls.at(-1)).toEqual(['draw', 0.8, 'lighter']);
  });

  it('is drawn mirrored as it points left, and not at all edge-on', () => {
    expect(drawAt(200).find(([name]) => name === 'scale')[1]).toBeCloseTo(-1);
    expect(drawAt(100)).toEqual([]);
  });
});
