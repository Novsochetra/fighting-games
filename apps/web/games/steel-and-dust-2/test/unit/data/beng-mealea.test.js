import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { DOVE_TELL } from '../../../src/data/missions/specs/24-beng-mealea-tells.js';
import { BENG_MEALEA } from '../../../src/data/missions/specs/24-beng-mealea.js';
import { floorBelow, groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const GAME_ASSETS = join(import.meta.dirname, '../../../assets');
const ASSETS = join(GAME_ASSETS, 'backdrops/beng-mealea');
const mission = MISSIONS.find((one) => one.theme === 'bengMealea');
const backdrop = PAINTED_BACKDROPS.bengMealea;
const specs = BENG_MEALEA.zones;
const zoneNamed = (scene) => mission.zones.find((zone) => zone.scene === scene);

const hidingIn = (spec) => (spec.waves ?? []).filter((wave) => wave.ambush === 'hide');
const standingIn = (zone) => zone.waves.flatMap(({ standing = [] }) => standing);
const raidersIn = (zone) => [
  ...zone.waves.flatMap(({ kinds }) => kinds),
  ...standingIn(zone).map(({ kind }) => kind),
];

const streetAt = (x) => (waterAt(mission.terrain, x)?.lake ? 184 : groundAt(mission.terrain, x));

describe("Beng Mealea's covers and ambushes", () => {
  it('hide every raider behind a cover of his own zone big enough for him, a dove on it', () => {
    for (const spec of specs) {
      for (const wave of hidingIn(spec)) {
        const cover = spec.covers.find(([at]) => at === wave.cover);

        expect(cover, spec.label).toBeDefined();
        expect(cover[2].width, cover[1]).toBeGreaterThanOrEqual(30);
        expect(cover[2].height, cover[1]).toBeGreaterThanOrEqual(36);
        expect(wave.tell).toBe(DOVE_TELL);
      }
    }
  });

  it('leave some covers empty, so the player never knows which one hides a raider', () => {
    const empty = specs.flatMap((spec) => {
      const hiding = hidingIn(spec).map((wave) => wave.cover);

      return (spec.covers ?? []).filter(([at]) => !hiding.includes(at));
    });

    expect(empty.length).toBeGreaterThanOrEqual(4);
  });
});

describe("Beng Mealea's raiders", () => {
  it('bring the pole and the oar in at once, and the timber where the old spans are', () => {
    const firstZone = (kind) => mission.zones.findIndex((zone) => raidersIn(zone).includes(kind));

    expect(firstZone('vaulter')).toBe(0);
    expect(firstZone('oarsman')).toBe(0);
    expect(firstZone('beamsman')).toBe(2);
  });

  it('bar the way with every Oar Brute, on the ground and never on a deck over it', () => {
    const brutes = mission.zones.flatMap(standingIn).filter(({ kind }) => kind === 'oarsman');
    const postOf = ({ x, raise }) =>
      floorBelow(mission.terrain, x, raise === undefined ? -Infinity : 184 - raise);

    expect(brutes).toHaveLength(3);
    for (const brute of brutes) {
      expect(postOf(brute), `at ${brute.x}`).toBe(groundAt(mission.terrain, brute.x));
    }
  });

  // a sling throws no more than 50 up or down; on a lake his mark goes by on a boat's deck
  it('post no slinger higher over the ground under him than he can throw down', () => {
    const tooHigh = mission.zones
      .filter(({ throwsDown }) => !throwsDown)
      .flatMap(standingIn)
      .filter(({ kind, raise }) => kind === 'sling' && raise !== undefined)
      .filter(({ x, raise }) => raise - (184 - streetAt(x)) >= 50);

    expect(tooHigh).toEqual([]);
  });

  it('set the first Span Breaker at the end of an old span, within his reach', () => {
    const field = zoneNamed('field');
    const breaker = standingIn(field).find(({ kind }) => kind === 'beamsman');
    const span = mission.fallingPlanks.find(({ x }) => x > breaker.x);

    expect(span.x - 32 - breaker.x).toBeLessThan(32);
    expect(span.y).toBe(184 - breaker.raise);
  });
});

describe("Beng Mealea's road", () => {
  it('drops old spans only over a floor with a way out, or over the bare column that stays', () => {
    for (const { x, y } of mission.fallingPlanks) {
      const under = Array.from({ length: 64 }, (_, i) => mission.terrain.heights[x - 32 + i]);

      expect(Math.min(...under), `span at ${x}`).toBeGreaterThan(y);
      expect(Math.min(...under), `span at ${x}`).toBeLessThanOrEqual(y + 64);
    }
  });

  it('shuts the way on with thorns, and brings a last wave behind them in from the other side', () => {
    for (const scene of ['causeway', 'roofs', 'passages']) {
      const zone = zoneNamed(scene);
      const last = zone.waves.at(-1);
      const fence = mission.fences.find(({ x }) => x > last.at && x < zone.right);

      expect(fence, zone.label).toBeDefined();
      expect(last.from, zone.label).toBe('left');
    }
  });

  it('has a ration in every zone fought on foot but the court', () => {
    const fed = mission.zones.map((zone) =>
      mission.crates.some(({ x }) => x > zone.left && x < zone.right),
    );

    expect(fed).toEqual([true, false, true, true, true, false]);
  });

  it('ends on the Ap, never the strongest boss of the game', () => {
    expect(mission.zones.at(-1).boss).toBe('ap');
    expect(ENEMY_TYPES.ap.boss).toBe(true);
    expect(ENEMY_TYPES.ap.hp).toBeLessThan(ENEMY_TYPES.guardian.hp);
  });
});

// the lamps are the light a player reads the dark by, and what her light troubles
describe("Beng Mealea's lamps", () => {
  const CLEAR = 20;
  // how far over what it stands on each kind of lamp burns
  const FLAMES = {
    'pass-lamp-pole': 69,
    'pass-lamp-block': 30,
    'pass-lamp-bowl': 8,
    'pass-lamp-hang': 12,
    'pass-lamp-bracket': 33,
  };

  it('stand on the floor, clear of whatever would hide them, or on the wall, a shelf or a chain', () => {
    const { left, right, crateAt } = zoneNamed('passages');
    const spec = specs.find(({ scene }) => scene === 'passages');
    const inTheWay = [
      ...spec.covers.map(([at]) => at),
      ...spec.breakables.filter(([, , where]) => !where).map(([at]) => at),
      ...spec.fallingBlocks.filter(({ stays }) => stays).map(({ at }) => at),
      ...spec.timberProps.map(({ at }) => at),
      crateAt,
    ];
    // the last of the dressing, over the picture of the wall their light is painted on
    const stands = spec.dress.slice(-spec.lamps.length);

    stands.forEach(([at, piece, raise], i) => {
      const floor = 184 - groundAt(mission.terrain, left + at);
      const nearest = Math.min(...inTheWay.map((other) => Math.abs(other - at)));

      expect(left + at).toBeLessThan(right);
      expect(spec.lamps[i][1] - floor - raise, `lamp ${i}`).toBe(FLAMES[piece]);
      expect(raise ? CLEAR : nearest, `lamp ${i}`).toBeGreaterThanOrEqual(CLEAR);
    });
  });
});

describe("Beng Mealea's pictures", () => {
  it('have the raft its stones and its stack of boards where a hero stands on them', () => {
    const { file, roofs, deckLeft, topY } = BOAT_KINDS.bmRaft;
    const raft = readPngAlpha(join(GAME_ASSETS, 'sprites/boats', file));
    const topOf = (x) =>
      Array.from({ length: raft.height }, (_, y) => y).find((y) => raft.alpha(x, y));

    for (const [from, width, rise] of roofs) {
      for (let x = deckLeft + from; x < deckLeft + from + width; x++) {
        expect(Math.abs(topOf(x) - (topY - rise)), `column ${x}`).toBeLessThanOrEqual(2);
      }
    }
  });

  it('show a pillar wherever the hair of the Ap is stopped by one', () => {
    const { pillars, dress } = specs.at(-1);
    const drawn = dress.filter(([, piece]) => piece.startsWith('heap-pillar')).map(([at]) => at);

    expect(pillars).toHaveLength(2);
    expect(drawn).toEqual(pillars);
  });

  it('are all on disk: frames, decks, light on black and what its rides are drawn from', () => {
    const { dress, decks, fx, rides } = backdrop;
    const ridden = Object.values(rides).flatMap(({ carrier, shaft }) => [
      carrier.name,
      carrier.lit,
      ...shaft.layers.map((layer) => layer.name),
    ]);
    const names = [
      ...Object.values(dress).flatMap((piece) => piece.frames ?? []),
      ...Object.values(decks).map((deck) => deck.file),
      ...fx.map((name) => (name.includes('/') ? name : `fx/${name}`)),
      ...ridden.filter(Boolean),
    ];

    expect(names.filter((name) => !existsSync(join(ASSETS, `${name}.png`)))).toEqual([]);
  });

  it('have a color of the theme for every light and grade its scenes ask for', () => {
    const { grade } = PAINTED_THEMES.bengMealea;
    const asked = Object.values(backdrop.scenes).flatMap((scene) =>
      [scene.grade.multiply, scene.grade.sun].filter(Boolean).map(([name]) => name),
    );

    expect(asked.filter((name) => !grade[name])).toEqual([]);
  });
});
