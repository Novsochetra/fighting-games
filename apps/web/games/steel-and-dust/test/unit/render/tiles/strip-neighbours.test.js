import { describe, expect, it } from 'vitest';
import { roadMaterials } from '../../../../src/render/tiles/strip-neighbours.js';

const strip = (extra = {}) => ({ ready: true, settled: true, shading: { strip: true }, ...extra });
const kits = { clay: strip(), wood: strip(), stone: strip(), old: { ready: true, shading: {} } };
const zone = (kit, extra = {}) => ({ tiles: { kit, materials: [], ...extra } });
const span = { from: 1010, to: 2006 };
const past = (zones, given = kits) => roadMaterials({ zones }, 1, { span, kits: given });

describe('what a strip zone’s ground is laid in', () => {
  it('is its neighbours’ kits past the nearest column to the middle of the road', () => {
    expect(past([zone('clay'), zone('wood'), zone('stone')])).toEqual([
      { from: -Infinity, to: 1008, kit: 'clay' },
      { from: 2000, to: Infinity, kit: 'stone' },
    ]);
  });

  it('is what a neighbour wears there, after the zone’s own materials', () => {
    const own = { from: 900, to: 1100, kit: 'clay' };
    const before = zone('clay', { materials: [{ from: 990, to: 1100, kit: 'stone' }] });

    expect(past([before, zone('wood', { materials: [own] })])).toEqual([
      own,
      { from: -Infinity, to: 1008, kit: 'stone' },
    ]);
  });

  it('is its own alone past a ride, an older kit or one that never loaded', () => {
    const ridden = { ...zone('clay'), exit: { kind: 'lift' } };
    const lost = { ...kits, stone: strip({ ready: false }) };

    expect(past([ridden, zone('wood'), zone('old')])).toEqual([]);
    expect(past([undefined, zone('wood'), zone('stone')], lost)).toEqual([]);
    expect(past([zone('clay'), zone('old'), zone('stone')])).toEqual([]);
    expect(roadMaterials({ zones: [{}] }, 0, { span, kits })).toBeUndefined();
  });
});
