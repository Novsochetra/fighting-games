import { describe, expect, it } from 'vitest';
import { RENDER_SCALE, VIEW_HEIGHT } from '../../../src/config.js';
import { FALL_BEHIND, RIVER_AIR } from '../../../src/data/backdrops/phnom-kulen-air-river.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PLATFORM_SPRITES } from '../../../src/data/platform-sprites.js';

const KULEN = MISSIONS.find((mission) => mission.name === 'Phnom Kulen');
const RIVER = KULEN.zones.find(({ label }) => label === 'Carved River');
const loopsOf = (air) => air.filter(({ kind }) => kind === 'loops').flatMap(({ loops }) => loops);

// Bug: bright bamboo decks, a barricade too coarse to read and an orange dam whose water was cut
// by the screen's foot stood out of Phnom Kulen's road. The road has been laid anew since, and holds
// to the same rules
describe('Phnom Kulen, as the notes from the map tour found it', () => {
  it('lays no deck but what its own scene has painted, and no bright bamboo anywhere', () => {
    expect(KULEN.terrain.platforms.length).toBeGreaterThan(0);
    expect(KULEN.terrain.platforms.filter(({ bare }) => !bare)).toEqual([]);
    expect(PLATFORM_SPRITES.bamboo).toBeUndefined();
  });

  it("draws the barricade at the fighters' density, not too coarse to read", () => {
    expect(LAKE_SPRITES[LAKE_PROP_SETS.kulen.fence].density).toBe(RENDER_SCALE);
  });

  it('keeps the foot of its falling water on the screen, in the pool, under its own foam', () => {
    const [fall] = loopsOf(FALL_BEHIND);
    const foam = loopsOf(RIVER_AIR).find(({ frames }) => frames.length > 1);
    const pool = KULEN.shallows.find(
      ({ from, to }) => RIVER.left + fall.x > from && RIVER.left + fall.x < to,
    );

    expect(fall.foot).toBeGreaterThan(pool.level);
    expect(fall.foot).toBeLessThanOrEqual(foam.foot);
    expect(foam.foot).toBeLessThanOrEqual(VIEW_HEIGHT);
  });
});
