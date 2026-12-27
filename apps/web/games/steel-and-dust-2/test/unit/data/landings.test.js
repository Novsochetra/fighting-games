import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutLandings } from '../../../src/data/missions/landings.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME_ROOT = join(import.meta.dirname, '../../..');
const art = (name) => readPngAlpha(join(GAME_ROOT, 'assets/sprites/lake', LAKE_SPRITES[name].file));
const tonleSap = MISSIONS.find((mission) => mission.theme === 'tonleSap');

describe('the landings on the lake', () => {
  it('stand a pier on each bank of a lake, its deck end on the edge, and a raft mid-screen', () => {
    const zones = [
      { left: 1000, right: 2536 },
      { left: 2836, right: 3220 },
    ];
    const specs = [
      { lake: [60, 1476], piers: ['pierMarket', 'pierForest'] },
      { boss: 'crocKing', raft: 'poolRaft' },
    ];

    expect(layoutLandings(specs, zones)).toEqual([
      { kind: 'pierMarket', x: 1060, y: GROUND_Y },
      { kind: 'pierForest', x: 2476, y: GROUND_Y },
      { kind: 'poolRaft', x: 3028, y: GROUND_Y },
    ]);
  });

  it('lie at each lake that is crossed on the water, two on its banks, and one more in the pool of the Tonle Sap', () => {
    const withLandings = MISSIONS.filter((mission) => mission.landings.length);
    const lake = tonleSap.terrain.water.find((span) => span.lake);

    expect(withLandings.map((mission) => mission.theme)).toEqual([
      'tonleSap',
      'phnomDa',
      'samborPreiKuk',
      'bengMealea',
      'preahKhan',
    ]);
    expect(withLandings[4].landings.map(({ kind }) => kind)).toEqual([
      'pkFerryPostNear',
      'pkFerryPostFar',
    ]);
    expect(tonleSap.landings.map((landing) => [landing.kind, landing.x])).toEqual([
      ['pierMarket', lake.from],
      ['pierForest', lake.to],
      ['poolRaft', (tonleSap.zones[3].left + tonleSap.zones[3].right) / 2],
    ]);
  });

  it('cover the whole width of the boss screen with the raft, but for a step at each side', () => {
    const pool = tonleSap.zones.find((zone) => zone.boss);
    const raft = art('poolRaft');

    expect(raft.width).toBeLessThan(pool.right - pool.left);
    expect(raft.width).toBeGreaterThan((pool.right - pool.left) * 0.85);
  });
});

describe('the landing sprites', () => {
  // the road's boards start one row over the line a fighter's feet stand on, and so does a
  // landing's deck; a post or a lamp may stand up over the boards
  it("have a landing's deck boards start one row over its anchor beside the anchor", () => {
    const decks = {
      pierMarket: [-40, -1],
      pierForest: [1, 120],
      poolRaft: [-150, 150],
      spStageNear: [-90, -1],
      spStageFar: [1, 46],
    };
    const solidShare = (image, y, [from, to], anchorX) => {
      let solid = 0;
      for (let x = anchorX + from; x <= anchorX + to; x++) {
        solid += image.alpha(x, y) === 255 ? 1 : 0;
      }

      return solid / (to - from + 1);
    };
    for (const [name, span] of Object.entries(decks)) {
      const { anchorX, anchorY } = LAKE_SPRITES[name];
      const image = art(name);

      expect(solidShare(image, anchorY - 1, span, anchorX), name).toBeGreaterThan(0.75);
      expect(solidShare(image, anchorY, span, anchorX), name).toBeGreaterThan(0.95);
      expect(solidShare(image, anchorY - 2, span, anchorX), name).toBeLessThan(0.5);
    }
  });

  it('never end a piece flush with the edge of its frame, where it would look sliced off', () => {
    for (const name of ['pierMarket', 'pierForest', 'poolRaft', 'spStageNear', 'spStageFar']) {
      const image = art(name);
      for (let y = 0; y < image.height; y++) {
        expect(image.alpha(image.width - 1, y), `${name} right edge, row ${y}`).toBe(0);
      }

      for (let x = 0; x < image.width; x++) {
        expect(image.alpha(x, 0), `${name} top edge, column ${x}`).toBe(0);
      }
    }
  });
});
