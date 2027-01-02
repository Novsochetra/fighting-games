import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutLandings } from '../../../src/data/missions/landings.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME_ROOT = join(import.meta.dirname, '../../..');
const art = (name) => readPngAlpha(join(GAME_ROOT, 'assets/sprites/lake', LAKE_SPRITES[name].file));

describe('the landings on the lake', () => {
  it('stand a pier on each bank of a lake, its deck end on the edge', () => {
    const zones = [
      { left: 1000, right: 2536 },
      { left: 2836, right: 3220 },
    ];
    const specs = [
      { lake: [60, 1476], piers: ['spStageNear', 'spStageFar'] },
      { boss: 'pressureKing' },
    ];

    expect(layoutLandings(specs, zones)).toEqual([
      { kind: 'spStageNear', x: 1060, y: GROUND_Y },
      { kind: 'spStageFar', x: 2476, y: GROUND_Y },
    ]);
  });

  it('lie at each lake that is crossed on the water, two on its banks', () => {
    const withLandings = MISSIONS.filter((mission) => mission.landings.length);

    expect(withLandings.map((mission) => mission.theme)).toEqual([
      'phnomDa',
      'samborPreiKuk',
      'bengMealea',
      'preahKhan',
    ]);
    expect(withLandings[3].landings.map(({ kind }) => kind)).toEqual([
      'pkFerryPostNear',
      'pkFerryPostFar',
    ]);
  });
});

describe('the landing sprites', () => {
  // the road's boards start one row over the line a fighter's feet stand on, and so does a
  // landing's deck; a post or a lamp may stand up over the boards
  it("have a landing's deck boards start one row over its anchor beside the anchor", () => {
    const decks = {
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
    for (const name of ['spStageNear', 'spStageFar']) {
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
