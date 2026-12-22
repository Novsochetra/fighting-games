import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutOilFires } from '../../../src/data/missions/oil-fires-layout.js';
import { createCampfires } from '../../../src/sim/hazards/campfires.js';

const FLAT = { heights: null, platforms: [], water: [] };

describe('burning oil on the road', () => {
  it('lays each zone offset on the road as a fire that is not drawn as a campfire', () => {
    const fires = layoutOilFires(
      [{ oilFires: [40] }, {}, { oilFires: [10, 20] }],
      [{ left: 100 }, { left: 600 }, { left: 1000 }],
      FLAT,
    );

    expect(fires).toEqual([
      { x: 140, y: 184, unseen: true },
      { x: 1010, y: 184, unseen: true },
      { x: 1020, y: 184, unseen: true },
    ]);
  });

  it('burns and singes as a campfire does, still unseen, and leaves every campfire as it was', () => {
    const [oil, camp] = createCampfires([
      { x: 10, y: 184, unseen: true },
      { x: 50, y: 184 },
    ]);

    expect(oil).toEqual({ x: 10, y: 184, singe: 0, unseen: true });
    expect(camp).toEqual({ x: 50, y: 184, singe: 0 });
  });

  it("burns only in Banteay Srei's galleries", () => {
    const citadel = MISSIONS.find((mission) => mission.theme === 'banteaySrei');
    const unseen = MISSIONS.flatMap((mission) => mission.campfires.filter((fire) => fire.unseen));

    expect(unseen).toHaveLength(3);
    expect(citadel.campfires.filter((fire) => fire.unseen)).toHaveLength(3);
  });
});
