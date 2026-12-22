import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { waterAt } from '../../../src/data/missions/moats.js';
import { groundAt, highestSurfaceAt, layoutTerrain } from '../../../src/data/missions/terrain.js';
import { layoutTopples } from '../../../src/data/missions/topples-layout.js';
import { SHORE, toppleSpan } from '../../../src/data/topples.js';
import { pngSize } from '../../support/png-size.js';

const GAME_ROOT = join(import.meta.dirname, '../../../');
const ZONES = [{ left: 300, right: 1068, waves: [{}] }];
const SPEC = {
  ground: [
    [0, 48],
    [400, 48],
    [400, -16],
    [528, -16],
    [528, 48],
    [700, 48],
  ],
  platforms: [{ at: 440, width: 32, top: 8, kind: 'tile' }],
  topples: [
    {
      at: 400,
      top: 48,
      length: 128,
      look: 'tower',
      deck: 'spTowerBridge',
      shores: [{ at: 420 }, { at: 450 }, { at: 360 }],
    },
    { at: 600, top: 48, length: 70, look: 'terracePier', direction: -1 },
  ],
};
const terrain = layoutTerrain([SPEC], ZONES, 1400);

describe("a zone's things to fell", () => {
  const [tower, pier] = layoutTopples([SPEC], ZONES, terrain);

  it('stand where they fall from, each shore on the first floor under the walk line', () => {
    expect(tower).toMatchObject({ x: 700, y: GROUND_Y - 48, length: 128, direction: 1, zone: 0 });
    expect(tower.shores.map(({ x, y }) => [x, GROUND_Y - y])).toEqual([
      [720, -16],
      [750, 8],
      [660, 48],
    ]);
  });

  it('are struck on their own trunk without shores, on the side they do not fall to', () => {
    expect(pier.shores).toEqual([{ x: 910, y: GROUND_Y - 48, trunk: true }]);
    expect(pier.deck).toBeNull();
    expect(toppleSpan(pier)).toEqual({ from: 830, to: 900 });
  });
});

const placed = MISSIONS.flatMap((mission) =>
  mission.topples.map((topple) => ({ mission, topple, art: PAINTED_BACKDROPS[mission.theme] })),
);
const label = ({ mission, topple }) => `${mission.name}: ${topple.look} at ${topple.x}`;

describe('how long a thing to fell takes to give way', () => {
  it('is its own where it says so', () => {
    const [tower] = SPEC.topples;
    const [slow, plain] = layoutTopples(
      [{ ...SPEC, topples: [{ ...tower, give: 36 }, tower] }],
      ZONES,
      terrain,
    );

    expect(slow.give).toBe(36);
    expect(plain).not.toHaveProperty('give');
  });

  // the pier's one shore stands far from its far end, up a stair of fallen brick
  it.each([
    ['shell', 42],
    ['tower', 36],
    ['pier', 44],
  ])('leaves time to step out from under the %s, over a bed walled at both ends', (look, give) => {
    const { topple } = placed.find((one) => one.topple.look === look);

    expect(topple.give).toBe(give);
  });
});

describe.skipIf(!placed.length)('every bridge to fell on the roads', () => {
  it('reaches from bank to bank, both within a step of its walk line', () => {
    for (const one of placed.filter(({ topple }) => topple.deck)) {
      const { from, to } = toppleSpan(one.topple);
      for (const bank of [from - 2, to + 2]) {
        const rise = highestSurfaceAt(one.mission.terrain, bank);
        expect(Math.abs(rise - one.topple.y), `${label(one)}, bank ${bank}`).toBeLessThanOrEqual(8);
      }
    }
  });

  it('has its shores on a floor, 20 apart, and one the hero can strike from the near side', () => {
    for (const one of placed) {
      const { shores, x, direction } = one.topple;
      const places = shores.map((shore) => shore.x).sort((first, second) => first - second);
      places.slice(1).forEach((place, i) => {
        expect(place - places[i], label(one)).toBeGreaterThanOrEqual(SHORE.halfWidth * 2);
      });
      for (const shore of shores) {
        const deep = waterAt(one.mission.terrain, shore.x);
        expect(!deep || shore.y < groundAt(one.mission.terrain, shore.x), label(one)).toBe(true);
      }

      const nearest = Math.min(...shores.map((shore) => direction * (shore.x - x)));
      expect(nearest, label(one)).toBeLessThan(96);
    }
  });

  it('is painted: a strip with a frame for each angle, a deck to walk, rubble where it has none', () => {
    for (const one of placed) {
      const { folder, topples, decks } = one.art;
      const sizeOf = (name) => pngSize(join(GAME_ROOT, `assets/backdrops/${folder}/${name}.png`));
      const look = topples[one.topple.look];
      const strip = sizeOf(look.file);
      expect([strip.width, strip.height], label(one)).toEqual([
        look.frame[0] * (4 + look.fall.length),
        look.frame[1],
      ]);
      expect(sizeOf(look.left ?? look.file), label(one)).toEqual(strip);
      if (one.topple.deck) {
        const deck = decks[one.topple.deck];
        expect(sizeOf(deck.file).width, label(one)).toBeGreaterThan(one.topple.length);
      } else {
        expect(sizeOf(look.rubble.file).width, label(one)).toBe(look.rubble.frame[0]);
      }
    }
  });
});
