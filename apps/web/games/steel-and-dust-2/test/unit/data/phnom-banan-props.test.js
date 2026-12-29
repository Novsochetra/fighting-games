import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { PHNOM_BANAN as BACKDROP } from '../../../src/data/backdrops/phnom-banan.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { propPicture } from '../../../src/data/prop-picture.js';
import { TEMPLE_BOULDER } from '../../../src/data/temple-boulders.js';
import { rollOn } from '../../../src/sim/hazards/boulder-roll.js';
import { pngSize } from '../../support/png-size.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const { terrain } = mission;
const asset = (path) => new URL(`../../../assets/${path}`, import.meta.url);
const dressSize = (name) => pngSize(asset(`backdrops/phnom-banan/dress/${name}.png`));

describe('what stands and hangs on the road of Phnom Banan', () => {
  it('is drawn from sheets of its own, each as wide as its frames', () => {
    const { breakables, fence, boulder } = LAKE_PROP_SETS.phnomBanan;
    const planks = mission.fallingPlanks.map((plank) =>
      propPicture(LAKE_PROP_SETS.phnomBanan, 'planks', plank),
    );

    expect(new Set(planks)).toEqual(new Set(['pbSpan', 'pbCliffPlanks']));
    for (const name of [breakables, fence, boulder, ...planks]) {
      const { file, frameWidth, frameHeight, frames } = LAKE_SPRITES[name];

      expect(file.startsWith('pb-'), name).toBe(true);
      expect(pngSize(asset(`sprites/lake/${file}`)), name).toEqual({
        width: frameWidth * frames,
        height: frameHeight,
      });
    }
  });

  it('hangs each dripstone by the length of its picture, over the head of whoever stands there', () => {
    const { height } = dressSize(BACKDROP.fallingBlocks.shatter);
    const dripstones = mission.fallingBlocks;

    expect(dripstones.length).toBeGreaterThan(0);
    for (const { x, hang, ceiling, floor } of dripstones) {
      expect(height - hang, `at ${x}`).toBeGreaterThanOrEqual(0);
      expect(height - hang, `at ${x}`).toBeLessThanOrEqual(2);
      expect(floor - (ceiling + hang), `at ${x}`).toBeGreaterThan(48);
    }
  });

  it('hangs the tub from the roof itself, and its cut rope from the same hook', () => {
    const { prop, propFallen } = BACKDROP.fallingBlocks;
    for (const { x, floor } of mission.timberProps) {
      const roof = terrain.ceilings.find(({ from, to }) => x >= from && x < to);

      expect(dressSize(prop).height, `at ${x}`).toBe(floor - roof.bottom);
      expect(dressSize(propFallen).height, `at ${x}`).toBe(floor - roof.bottom);
    }
  });

  it('lets a stone roll at least half a screen before the drain stops it', () => {
    for (const { x } of mission.boulders) {
      const from = x + VIEW_WIDTH / 2;
      const boulder = { x: from, y: groundAt(terrain, from), vy: 0, rolled: 0 };
      while (rollOn(terrain, boulder) && boulder.rolled < VIEW_WIDTH * 2) {
        // it rolls until the ground stops it
      }

      expect(boulder.rolled, `from ${from}`).toBeGreaterThan(VIEW_WIDTH / 2);
      expect(boulder.x, `from ${from}`).toBeLessThan(x + TEMPLE_BOULDER.diameter);
    }
  });

  it('bars the way with a barricade only where nobody fights, so no raider comes in behind it', () => {
    const fights = mission.zones.flatMap(({ waves }) => waves.map(({ at }) => at));
    for (const { x } of mission.fences) {
      const near = fights.filter((at) => Math.abs(x - at) < VIEW_WIDTH * 0.7);

      expect(near, `at ${x}`).toEqual([]);
    }
  });
});
