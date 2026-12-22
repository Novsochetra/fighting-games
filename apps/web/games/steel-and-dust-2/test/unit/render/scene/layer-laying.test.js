import { describe, expect, it } from 'vitest';
import { laidWith, layerStrength } from '../../../../src/render/scene/layer-laying.js';

function settingsOf(laying) {
  const set = [];
  const context = new Proxy({}, { set: (_, name, value) => set.push([name, value]) });
  laidWith(context, laying, () => set.push('drawn'));

  return set;
}

describe('how a layer is laid on', () => {
  it('leaves the canvas alone for a plain layer', () => {
    expect(settingsOf({ alpha: 1, veiled: false })).toEqual(['drawn']);
  });

  it('veils a fading layer and puts the canvas back', () => {
    expect(settingsOf({ alpha: 0.5, veiled: true })).toEqual([
      ['globalAlpha', 0.5],
      'drawn',
      ['globalAlpha', 1],
    ]);
  });

  it('adds a layer of light (`blend`) and lays the next one as before', () => {
    expect(settingsOf({ alpha: 1, blend: 'lighter' })).toEqual([
      ['globalCompositeOperation', 'lighter'],
      'drawn',
      ['globalCompositeOperation', 'source-over'],
    ]);
  });

  it('thickens dust as a tower lands, never past whole', () => {
    const landed = { tickCount: 40, topples: [{ landedAt: 40 }] };

    expect(layerStrength({}, landed)).toBe(1);
    expect(layerStrength({ alpha: 0.4 }, landed)).toBe(0.4);
    expect(layerStrength({ alpha: 0.4, stirs: 2 }, landed)).toBe(0.8);
    expect(layerStrength({ alpha: 0.4, stirs: 5 }, landed)).toBe(1);
  });
});
