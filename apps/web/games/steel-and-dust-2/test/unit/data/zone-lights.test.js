import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { layoutZoneLights } from '../../../src/data/missions/zone-lights.js';

describe("a zone's own light", () => {
  it('stands a cone of daylight at its spot, from the rise of its hole to the rise of its floor', () => {
    const [cone] = layoutZoneLights(
      [{ kind: 'cone', at: 120, topRise: 136, floorRise: 16, topWidth: 40, floorWidth: 64 }],
      300,
    );

    expect(cone).toMatchObject({ x: 420, top: GROUND_Y - 136, floor: GROUND_Y - 16, topWidth: 40 });
  });

  it('lays a wash over its span, from the top of the view to under the road unless it says', () => {
    const [whole, band] = layoutZoneLights(
      [
        { kind: 'wash', color: 'dark', from: -300, to: 1152, alpha: 0.28 },
        { kind: 'wash', color: 'amber', from: 246, to: 274, topRise: 124, bottomRise: 64 },
      ],
      300,
    );

    expect(whole).toMatchObject({ from: 0, to: 1452, top: GROUND_Y - 216, bottom: GROUND_Y + 32 });
    expect(band).toMatchObject({ from: 546, to: 574, top: GROUND_Y - 124, bottom: GROUND_Y - 64 });
  });

  it("sets a lamp's glow centred on its spot, its middle row on its rise", () => {
    const [glow] = layoutZoneLights([{ kind: 'glow', piece: 'pool-amber', at: 136, rise: 2 }], 300);

    expect(glow).toMatchObject({ x: 436, y: GROUND_Y - 2, piece: 'pool-amber' });
  });

  it('sets a pool of warm light the same way', () => {
    const [pool] = layoutZoneLights([{ kind: 'pool', size: 'small', at: 136, rise: 40 }], 300);

    expect(pool).toEqual({
      kind: 'pool',
      size: 'small',
      at: 136,
      rise: 40,
      x: 436,
      y: GROUND_Y - 40,
    });
  });
});
