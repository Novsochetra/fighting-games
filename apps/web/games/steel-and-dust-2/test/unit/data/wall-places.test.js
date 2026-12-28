import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { layoutWallPlaces } from '../../../src/data/missions/wall-places.js';
import { missionEnemyKinds } from '../../../src/data/missions/mission-enemies.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import {
  LEAVING,
  WAKING,
  WALL_EYES,
  YIELDING,
  partAt,
  partTicks,
} from '../../../src/data/wall-soldiers.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { chhmar } from '../../support/wall-game.js';

const HALF_WIDE = 12;

describe('the places of a carved wall', () => {
  it("are laid out along the road from a zone's own", () => {
    const specs = [
      {},
      {
        wallPlaces: [
          [40, 38, 'stonespear', { facing: -1 }],
          [90, 40, 'stonedrum'],
        ],
      },
    ];
    const zones = [{ left: 0 }, { left: 1000 }];

    expect(layoutWallPlaces(specs, zones)).toEqual([
      { x: 1040, y: 146, kind: 'stonespear', facing: -1, zone: 1 },
      { x: 1090, y: 144, kind: 'stonedrum', facing: 1, zone: 1 },
    ]);
  });

  it('hold only soldiers who can step out, on a road that loads their sheets', () => {
    for (const [index, { wallPlaces = [], theme }] of MISSIONS.entries()) {
      for (const { kind } of wallPlaces) {
        expect(ENEMY_TYPES[kind], theme).toMatchObject({ wakes: true, goesHome: true });
        expect(missionEnemyKinds(index), theme).toContain(kind);
      }
    }
  });

  it('stand over the road before them and clear of what a raider hides behind', () => {
    const { wallPlaces, terrain, covers } = chhmar();
    expect(wallPlaces.length).toBeGreaterThan(5);

    for (const { x, y } of wallPlaces) {
      expect(groundAt(terrain, x) - y, `at ${x}`).toBeGreaterThanOrEqual(-4);
      const inFront = covers.filter((cover) => Math.abs(cover.x - x) < cover.halfWidth + HALF_WIDE);
      expect(inFront, `at ${x}`).toEqual([]);
    }
  });

  it('are in a zone of both last fights, whose soldiers go home when it is won', () => {
    const { zones, wallPlaces } = chhmar();
    const asking = zones.filter((zone) => zone.soldiersGoHome);

    expect(asking.map(({ scene }) => scene)).toEqual(['gallery', 'heart']);
    for (const zone of asking) {
      expect(wallPlaces.some((place) => zones[place.zone] === zone)).toBe(true);
    }
  });
});

describe("the parts of a soldier's way", () => {
  it('follow each other and end', () => {
    const [[first, ticks], [second]] = WAKING;

    expect(partAt(WAKING, 0)).toEqual({ name: first, since: 0, share: 0 });
    expect(partAt(WAKING, ticks)).toMatchObject({ name: second, since: 0 });
    for (const parts of [WAKING, YIELDING, LEAVING]) {
      const all = parts.reduce((sum, [, lasts]) => sum + lasts, 0);
      expect(partAt(parts, all - 1).name).toBe(parts[parts.length - 1][0]);
      expect(partAt(parts, all)).toBeNull();
    }

    expect(partTicks(WAKING, 'seam')).toBe(ticks);
  });
});

describe("the sheets of the wall's soldiers", () => {
  it('have every strip the event asks for', () => {
    for (const kind of Object.keys(WALL_EYES)) {
      expect(ENEMY_SPRITES[kind].strips, kind).toMatchObject({
        kneel: { frames: 4 },
        wall: { frames: 2 },
        seam: { frames: 8 },
        wake: { frames: 7 },
      });
    }
  });
});
