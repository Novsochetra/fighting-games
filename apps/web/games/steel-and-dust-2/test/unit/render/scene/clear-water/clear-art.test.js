import { describe, expect, it } from 'vitest';
import { clearFrame } from '../../../../../src/render/scene/clear-water/clear-art.js';
import { loadFlood } from '../../../../../src/render/scene/flood/flood-art.js';
import { clearArt } from '../../../../support/clear-art.js';
import { sketchContext } from '../../../../support/flood-art.js';

const loaders = {
  createImage: () => ({}),
  createCanvas: () => ({ getContext: () => sketchContext() }),
  baseUrl: '',
};

const load = (spec) => loadFlood(loaders, spec);

describe('the pictures of clear water', () => {
  it('are loaded beside the flood’s by a road that asks for them, its looks’ own among them', () => {
    const art = load({ folder: 'neak-pean', flood: true, clearWater: true, floodLooks: ['pools'] });
    expect(art.clear).toBe(true);
    expect(art['clear-line']).toHaveLength(4);
    expect(art['pools-clear-depth'][0].image.src).toBe(
      'assets/backdrops/neak-pean/fx/pools-clear-depth-0.png',
    );
    expect(art['pools-weir']).toBeUndefined();
  });

  it('are none of a road of silt', () => {
    const art = load({ folder: 'neak-pean', flood: true });
    expect([art.clear, art.caustics]).toEqual([undefined, undefined]);
  });

  it('play round in the look of the water, or the plain one', () => {
    const art = clearArt();
    expect(clearFrame(art, 'clear-depth', { look: 'pools' }).image.name).toBe('pool depth');
    expect(clearFrame(art, 'clear-depth', { look: 'edge' }).image.name).toBe('depth');
    expect(clearFrame(art, 'clear-line', { tick: 13 * 5 })).toBe(art['clear-line'][1]);
    expect(clearFrame({ weir: [{ ready: false }] }, 'weir')).toBeNull();
  });
});
