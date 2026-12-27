import { describe, expect, it } from 'vitest';
import { BREAKABLE_KINDS, FALLING_PLANKS, FENCE } from '../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';

const KULEN = MISSIONS.find((mission) => mission.name === 'Phnom Kulen');
const { terrain } = KULEN;
const zoneOf = (x) => KULEN.zones.find((zone) => x >= zone.left && x < zone.right);
const isLevel = (from, to) =>
  new Set(Array.from({ length: to - from + 1 }, (_, i) => groundAt(terrain, from + i))).size === 1;

describe("Phnom Kulen's obstacles", () => {
  it('draw the jars, stakes and planks from the road its own sheets, in the lake sheets frames', () => {
    expect(KULEN.lakeProps).toBe('kulen');
    for (const [role, name] of Object.entries(LAKE_PROP_SETS.kulen)) {
      const own = LAKE_SPRITES[name];
      const lake = LAKE_SPRITES[LAKE_PROP_SETS.lake[role]];
      const { density = 1 } = own;
      expect(own.frameWidth / density, role).toBe(lake.frameWidth);
      expect(own.frameHeight / density, role).toBe(lake.frameHeight);
      expect(own.frames, role).toBe(lake.frames);
    }
  });

  it('stand every breakable and fence on level ground in a fighting zone, clear of the gully', () => {
    const standing = [
      ...KULEN.breakables.map(({ x, kind }) => [x, BREAKABLE_KINDS[kind].halfWidth]),
      ...KULEN.fences.map(({ x }) => [x, FENCE.halfWidth]),
    ];
    expect(standing.length).toBeGreaterThanOrEqual(10);
    for (const [x, halfWidth] of standing) {
      expect(zoneOf(x)?.boss ?? null, `${x}`).toBeNull();
      expect(isLevel(x - halfWidth, x + halfWidth), `${x}`).toBe(true);
      expect(waterAt(terrain, x - halfWidth) ?? waterAt(terrain, x + halfWidth), `${x}`).toBe(null);
    }
  });

  it('bridge the trail gully with the planks, flush with the banks and over both of them', () => {
    const [plank] = KULEN.fallingPlanks;
    const half = FALLING_PLANKS.width / 2;
    const gap = waterAt(terrain, plank.x);

    expect(zoneOf(plank.x).label).toBe('Kulen Trail');
    expect(plank.y).toBe(groundAt(terrain, gap.from - 1));
    expect(gap.from).toBeGreaterThan(plank.x - half);
    expect(gap.to).toBeLessThan(plank.x + half);
  });
});
