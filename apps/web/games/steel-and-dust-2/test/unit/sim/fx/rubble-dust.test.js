import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { rubbleDust } from '../../../../src/sim/fx/particles.js';

const ROAD = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const GALLERY = MISSIONS[ROAD].zones.findIndex(({ scene }) => scene === 'gallery');
const dustIn = (missionIndex, zoneIndex) => rubbleDust({ missionIndex, stage: { zoneIndex } });

describe('the dust of old stone and wood that comes down', () => {
  // Bug: the brown slabs of the galleries fell in the grey-green dust of old roots.
  it("is the zone's own", () => {
    expect(dustIn(ROAD, GALLERY)).toBe(FX_COLORS.galleryDust);
  });

  it('is that of old roots on a road with none, as it was', () => {
    expect(dustIn(0, 0)).toBe(FX_COLORS.rootDust);
  });
});
