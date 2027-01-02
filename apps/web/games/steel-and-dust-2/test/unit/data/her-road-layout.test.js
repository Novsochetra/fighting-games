import { describe, expect, it } from 'vitest';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../src/data/missions/moats.js';

const LEFT = 300;

function laid(zone) {
  return layoutMission(
    {
      name: 'Test',
      theme: 'pineRidge',
      crates: ['ration'],
      endWall: 'tpDoorBroken',
      zones: [
        {
          screens: 2,
          ground: [
            [-300, 0],
            [200, 0],
            [200, -16],
            [768, -16],
          ],
          waves: [['knife']],
          ...zone,
        },
      ],
    },
    0,
  );
}

describe("a derrick's place on the road", () => {
  it('is its pulley in the world, its block still until the wave it is loosed in', () => {
    const [plain, own] = laid({
      derricks: [
        { at: 100, top: 150, length: 120, reach: 60, beat: 200 },
        { at: 400, top: 160, length: 120, reach: 60, beat: 200, first: 'left', wave: 2, art: 'b' },
      ],
    }).derricks;

    expect(plain).toMatchObject({ x: LEFT + 100, y: 34, side: 1, zone: 0, wave: 0 });
    expect(plain).not.toHaveProperty('art');
    expect(own).toMatchObject({ x: LEFT + 400, side: -1, wave: 2, art: 'b' });
  });
});

describe("her light's way through a zone", () => {
  it('runs from stop to stop to the wall she goes through', () => {
    const { lures } = laid({
      lure: {
        from: 50,
        stops: [
          { at: 120, rise: 40, until: 'loot' },
          { at: 300, rise: 20, until: 'fright', behind: true },
        ],
        out: 700,
      },
    });

    expect(lures).toEqual([
      {
        zone: 0,
        from: LEFT + 50,
        stops: [
          { x: LEFT + 120, y: 144, until: 'loot' },
          { x: LEFT + 300, y: 164, until: 'fright', behind: true },
        ],
        out: LEFT + 700,
      },
    ]);
  });

  it('may only drift by far down in a bay', () => {
    const { luresBelow } = laid({ lureBelow: [{ from: 200, to: 300, rise: 20 }] });

    expect(luresBelow).toEqual([{ zone: 0, from: LEFT + 200, to: LEFT + 300, y: 164 }]);
  });
});

describe("a zone's lamps", () => {
  const lamps = [
    [40, 48],
    [90, 50],
    [140, 52],
  ];

  it('are known by their place in the list, and burn all the way in most zones', () => {
    const laidLamps = laid({ lamps }).lamps;

    expect(laidLamps.map(({ place }) => place)).toEqual([0, 1, 2]);
    expect(laidLamps[1]).toMatchObject({ x: LEFT + 90, y: 134, zone: 0, left: LEFT });
    expect(laidLamps.some((lamp) => 'turn' in lamp)).toBe(false);
  });

  it('go out from the right in a court, whose gate has one of its own', () => {
    const court = laid({ lamps, lampsOut: true, gateLamp: [360, 60] }).lamps;

    expect(court.map(({ turn }) => turn)).toEqual([2, 1, 0, undefined]);
    expect(court.at(-1)).toMatchObject({ place: 'gate', x: LEFT + 360, y: 124 });
  });
});

describe('waded water', () => {
  it('lies down to its own floor, as high as a pool or where the zone says', () => {
    const { shallows } = laid({
      shallows: [
        [200, 260, { wade: 0.6 }],
        [300, 340, { wade: 0.5, rise: -4, water: 'flood' }],
        [400, 420],
      ],
    });

    expect(shallows).toEqual([
      { from: LEFT + 200, to: LEFT + 260, wade: 0.6, level: POOL_LEVEL, foot: 201 },
      { from: LEFT + 300, to: LEFT + 340, wade: 0.5, level: 188, foot: 201, water: 'flood' },
      { from: LEFT + 400, to: LEFT + 420 },
    ]);
  });
});

describe('weak stones of a roof', () => {
  it('lie so high over their bay, as wide as the zone says, in its own picture', () => {
    const { slabs } = laid({ slabs: [[150, 64, 48]], slabArt: 'dress/weak' });

    expect(slabs).toEqual([{ x: LEFT + 150, y: 120, art: 'dress/weak', halfWidth: 24 }]);
  });

  it('are plain cracked slabs where the zone names no picture', () => {
    expect(laid({ slabs: [150] }).slabs).toEqual([{ x: LEFT + 150, y: 184 }]);
  });
});

describe('every road that names none of these', () => {
  // a river and a cave pool are waded there, and nothing else of this
  const WADED = ['phnomKulen'];

  it('has none of them', () => {
    const plain = MISSIONS.filter(({ theme }) => theme !== 'bengMealea');

    for (const { name, theme, derricks, lures, luresBelow, lamps, shallows, slabs } of plain) {
      expect([derricks, lures, luresBelow, lamps], name).toEqual([[], [], [], []]);
      expect(
        shallows.some((span) => 'wade' in span),
        name,
      ).toBe(WADED.includes(theme));
      expect(
        slabs.some((slab) => 'art' in slab),
        name,
      ).toBe(false);
    }
  });
});
