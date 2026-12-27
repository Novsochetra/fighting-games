import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { layoutBossPlaces } from '../../../src/data/missions/boss-places.js';

describe("the places of a boss's zone", () => {
  it('are laid on the road from its left wall', () => {
    const places = layoutBossPlaces(
      {
        perches: [
          { at: 84, rise: 72, high: true },
          { at: 172, rise: 32 },
        ],
        niche: { at: 172, rise: 35 },
        shelters: [[60, 116]],
      },
      1000,
    );

    expect(places).toEqual({
      perches: [
        { x: 1084, y: GROUND_Y - 72, high: true },
        { x: 1172, y: GROUND_Y - 32 },
      ],
      niche: { x: 1172, y: GROUND_Y - 35 },
      shelters: [[1060, 1116]],
    });
  });

  it('leave a zone that names none as it was', () => {
    expect(layoutBossPlaces({ boss: 'khan' }, 300)).toEqual({});
  });
});
