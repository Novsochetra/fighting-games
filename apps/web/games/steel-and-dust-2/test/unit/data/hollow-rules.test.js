import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';
import { layoutZoneTiles } from '../../../src/data/missions/tile-layout.js';
import { solidPictureProblems } from '../../support/solid-picture.js';

const HOLLOW_ROADS = MISSIONS.filter((mission) =>
  mission.zones.some((zone) => zone.tiles?.hollows.length),
);

// a hollow from over the screen down leaves no tile to look at: the zone's rock is its scene's paintings
const isLaidOfTiles = ({ tiles }) => tiles && !tiles.hollows.some(({ bottom }) => bottom < 0);

describe.skipIf(!HOLLOW_ROADS.length)('the picture of a road with hollows in it', () => {
  it('shows stone where its fighters meet it, and air where they do not', () => {
    for (const mission of HOLLOW_ROADS) {
      const found = mission.zones
        .filter(isLaidOfTiles)
        .flatMap((zone) =>
          solidPictureProblems(mission, zone).map((problem) => `${zone.label}: ${problem}`),
        );

      expect(found, mission.name).toEqual([]);
    }
  });
});

function problemsOf(spec) {
  const zone = { left: 304, right: 1072 };
  const terrain = layoutTerrain([spec], [zone], 1072);
  const tiles = layoutZoneTiles({ tiles: 'kit', ...spec }, zone);

  return solidPictureProblems({ terrain }, { ...zone, tiles });
}

const BANK = [
  [0, 0],
  [64, 0],
  [64, 48],
  [320, 48],
  [320, 0],
];

describe('what a zone draws as stone', () => {
  it('may be hollow under a road that stands on pillars at its ends', () => {
    expect(problemsOf({ ground: BANK, hollows: [[80, 304, 24]] })).toEqual([]);
  });

  it('may not look open where the ground stops whoever walks into it', () => {
    expect(problemsOf({ ground: BANK, hollows: [[64, 304, 24]] })).toEqual([
      'a wall looks open: 64 to 80',
    ]);
  });

  it('keeps the walk line over a hollow, on the grid', () => {
    expect(problemsOf({ ground: BANK, hollows: [[80, 96, 56]] })).toContain(
      'a hollow takes the walk line away: 80 to 96',
    );
    expect(problemsOf({ ground: BANK, hollows: [[84, 100, 24]] })).toContain(
      'off the grid: 80 to 96',
    );
  });

  it('hangs clear of the bodies under it', () => {
    const low = problemsOf({ ground: [[0, 0]], blocks: [[80, 96, 64, 16, { solid: true }]] });

    expect(low).toEqual(['stone at body height: 80 to 96']);
  });

  it('stops a head, or is jumped up through onto the deck on it', () => {
    const roof = [80, 176, 64, 48];
    const deck = { at: 80, width: 96, top: 64, kind: 'tile', bare: true };

    expect(problemsOf({ ground: [[0, 0]], blocks: [roof] })).toEqual([
      'a head goes through a roof: 80 to 176',
    ]);
    expect(problemsOf({ ground: [[0, 0]], blocks: [[...roof, { solid: true }]] })).toEqual([]);
    expect(problemsOf({ ground: [[0, 0]], blocks: [roof], platforms: [deck] })).toEqual([]);
    expect(
      problemsOf({ ground: [[0, 0]], blocks: [[...roof, { solid: true }]], platforms: [deck] }),
    ).toEqual(['a ceiling lies under a deck jumped up to: 80 to 176']);
  });
});
