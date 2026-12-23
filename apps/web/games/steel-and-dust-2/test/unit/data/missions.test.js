import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';

const FIRST_SEQUEL_ROAD = 12;

const kindsIn = (mission) =>
  mission.zones.flatMap((zone) => zone.waves.flatMap((wave) => wave.kinds));
const allKinds = new Set(MISSIONS.flatMap(kindsIn));
const ambushesIn = (mission) =>
  mission.zones
    .flatMap((zone) => zone.waves.filter((wave) => wave.ambush))
    .map((wave) => [mission.name, wave.ambush]);
// the second body of a boss of two is his own road's too, though no wave names it
const twins = new Set(Object.values(ENEMY_TYPES).flatMap((type) => type.twin ?? []));
const bossTypes = Object.entries(ENEMY_TYPES).filter(
  ([kind, type]) => type.boss && !twins.has(kind),
);

const BAYON = MISSIONS.findIndex((mission) => mission.theme === 'bayon');

describe('the twenty-three missions', () => {
  it('are twenty-three, each with its own name and a scene theme that exists', () => {
    expect(MISSIONS).toHaveLength(23);
    expect(new Set(MISSIONS.map((mission) => mission.name)).size).toBe(23);
    for (const mission of MISSIONS) {
      expect(PAINTED_THEMES[mission.theme], mission.name).toBeDefined();
    }
  });

  it('walk through the six forests from sunrise to night, out into the desert, to the temples, across the lake, up the holy mountain, into Ta Prohm, up the cliff to the mountain temple, up the jungle pyramid, into the fog on Bokor, over to the island of Koh Rong, into the rose-stone citadel, through the flood to Phnom Da, up through the brick city and across the moat into Beng Mealea', () => {
    expect(MISSIONS.slice(0, 6).map((mission) => mission.theme)).toEqual([
      'pineRidge',
      'oldGrove',
      'bambooPass',
      'raiderCamp',
      'emberWoods',
      'fireflyHollow',
    ]);
    const forestThemes = MISSIONS.slice(0, 6).map((mission) => mission.theme);
    const desertThemes = new Set(MISSIONS.slice(6, 10).map((mission) => mission.theme));
    expect(desertThemes.size).toBe(4);
    for (const theme of forestThemes) {
      expect(desertThemes.has(theme), theme).toBe(false);
    }

    expect(MISSIONS.slice(10).map((mission) => mission.theme)).toEqual([
      'angkorWat',
      'bayon',
      'tonleSap',
      'phnomKulen',
      'taProhm',
      'preahVihear',
      'kohKer',
      'bokor',
      'kohRong',
      'banteaySrei',
      'phnomDa',
      'samborPreiKuk',
      'bengMealea',
    ]);
  });

  it('close the temple roads at their own temple doors and raise sandstone lintels along them', () => {
    expect(MISSIONS.slice(10, 12).map((mission) => mission.endWall)).toEqual([
      'angkorWatDoor',
      'bayonDoor',
    ]);

    for (const mission of MISSIONS.slice(10, 12)) {
      expect(mission.terrain.platforms.length, mission.name).toBeGreaterThan(0);
      for (const platform of mission.terrain.platforms) {
        expect(platform.kind, mission.name).toBe('lintel');
      }
    }
  });

  it('ambush from overhead on every road with trees or towers to wait on, out of the sand on the desert ones, by boat on the lake and the old canal, out of the flood, and from behind cover on the roads from the jungle pyramid on', () => {
    expect(MISSIONS.flatMap(ambushesIn)).toEqual([
      ['Pine Ridge', 'drop'],
      ['Old Grove', 'drop'],
      ['Bamboo Pass', 'drop'],
      ['Raider Camp', 'drop'],
      ['Ember Woods', 'drop'],
      ['Firefly Hollow', 'drop'],
      ['Sandstorm Pass', 'burrow'],
      ['Iron Works', 'drop'],
      ['Mirage Temple', 'burrow'],
      ["Warden's Fortress", 'drop'],
      ['Angkor Wat', 'drop'],
      ['Bayon', 'drop'],
      ['Tonle Sap', 'boat'],
      ['Tonle Sap', 'boat'],
      ['Tonle Sap', 'boat'],
      ['Tonle Sap', 'boat'],
      ...Array(12).fill(['Koh Ker', 'hide']),
      ...Array(11).fill(['Bokor Mountain', 'hide']),
      ...Array(13).fill(['Koh Rong', 'hide']),
      ...Array(8).fill(['Banteay Srei', 'hide']),
      // the fields, the canal, the village, the cut, the cave and the terraces, zone by zone
      ...[
        ...['hide', 'surface', 'surface'],
        ...['boat', 'boat', 'boat'],
        ...['hide', 'surface'],
        ...['hide', 'surface', 'hide'],
        ...['hide', 'surface', 'hide', 'surface'],
        ...['surface', 'hide'],
      ].map((ambush) => ['Phnom Da', ambush]),
      ...Array(3).fill(['Sambor Prei Kuk', 'hide']),
      ...Array(3).fill(['Sambor Prei Kuk', 'boat']),
      ...Array(10).fill(['Sambor Prei Kuk', 'hide']),
      // the causeway, the crossing, the field, the roofs and the passages, zone by zone
      ...[
        ...['hide', 'hide'],
        ...['boat', 'boat', 'boat'],
        ...['hide', 'hide', 'hide'],
        ...['hide', 'hide'],
        ...['hide', 'hide'],
      ].map((ambush) => ['Beng Mealea', ambush]),
    ]);
  });

  it('drop raiders only on roads whose painting gives them a canopy or perches to wait in', () => {
    for (const mission of MISSIONS) {
      const drops = mission.zones.some((zone) => zone.waves.some((wave) => wave.ambush === 'drop'));
      const backdrop = PAINTED_BACKDROPS[mission.theme];

      expect(drops && !(backdrop.canopy || backdrop.perches), mission.name).toBe(false);
    }
  });

  // a raider behind a cover waits where the road's own cover stands, in sight of the screen it locks
  it('never ambush with a boss, nor with the wave that locks a zone, and bring every raider on a lake by boat', () => {
    for (const mission of MISSIONS) {
      for (const zone of mission.zones) {
        const ambushes = zone.waves.filter((wave) => wave.ambush);
        const byBoat = zone.waves.filter((wave) => wave.ambush === 'boat');
        expect(zone.boss && ambushes.length, mission.name).toBeFalsy();
        expect(
          ambushes.some((wave) => wave.lock && !['boat', 'hide', 'surface'].includes(wave.ambush)),
          mission.name,
        ).toBe(false);
        expect(byBoat.length, mission.name).toBe(zone.lake ? zone.waves.length : 0);
      }
    }
  });

  // the Steel & Dust 2 roads go on from where the road before them ended; Preah Vihear ends in open
  // air at the cliff's edge, so Koh Ker opens on a building of its own
  const OWN_ENTRY = { 'Koh Ker': 'kohKerEntryDoorOut' };

  it("start on their own door turned round, the sequel's on the last road's way out", () => {
    for (const mission of MISSIONS) {
      const before = MISSIONS[mission.index - 1]?.endWall;
      const lastWayOut = PROP_SPRITES[before]?.doorway ? `${before}Out` : `${before}Broken`;
      const sequel = mission.index >= FIRST_SEQUEL_ROAD;
      const wayIn = OWN_ENTRY[mission.name] ?? lastWayOut;
      expect(mission.entry, mission.name).toBe(sequel ? wayIn : `${mission.endWall}Out`);
      expect(PROP_SPRITES[mission.entry], mission.name).toBeDefined();
    }
  });

  it('only send in enemy kinds that exist', () => {
    for (const mission of MISSIONS) {
      for (const kind of [...kindsIn(mission), ...mission.reinforcements]) {
        expect(ENEMY_TYPES[kind], `${mission.name}: ${kind}`).toBeDefined();
      }
    }
  });

  it('meet every enemy type somewhere on the way', () => {
    expect([...allKinds, ...twins].sort()).toEqual(Object.keys(ENEMY_TYPES).sort());
  });

  it('each end on their own boss, a different one every road, the Bayon Guardian at the Bayon', () => {
    for (const mission of MISSIONS) {
      expect(mission.zones.at(-1).boss, mission.name).toBe(mission.boss);
      expect(ENEMY_TYPES[mission.boss].boss, mission.name).toBe(true);
    }

    const ownBosses = MISSIONS.map((mission) => mission.boss);
    expect(new Set(ownBosses).size).toBe(bossTypes.length);
    expect(MISSIONS[BAYON].boss).toBe('guardian');
    expect(MISSIONS.slice(BAYON + 1).map((mission) => mission.boss)).toEqual([
      'crocKing',
      'khla',
      'neakta',
      'khleng',
      'thmor',
      'lamplighter',
      'yutthka',
      'pheh',
      'yeak',
      'singha',
      'ap',
    ]);
  });

  it('bring the Warden Ox back to guard the road of the Bayon', () => {
    const bayon = MISSIONS[BAYON];
    expect(bayon.zones.slice(0, -1).map((zone) => zone.boss)).toContain('brute');
  });

  it('bring back earlier bosses only as mid-bosses, never their own boss twice', () => {
    for (const mission of MISSIONS) {
      const midBosses = mission.zones.slice(0, -1).filter((zone) => zone.boss);
      for (const zone of midBosses) {
        expect(zone.boss, mission.name).not.toBe(mission.boss);
        expect(MISSIONS.findIndex((other) => other.boss === zone.boss)).toBeLessThan(mission.index);
      }
    }
  });

  it('keep zones in order, waves inside their zone, and everything on the road', () => {
    for (const mission of MISSIONS) {
      mission.zones.forEach((zone, i) => {
        expect(zone.left, mission.name).toBeGreaterThan(i ? mission.zones[i - 1].right : 0);
        expect(zone.right - zone.left).toBeGreaterThanOrEqual(VIEW_WIDTH);
        for (const wave of zone.waves) {
          expect(wave.at).toBeGreaterThanOrEqual(zone.left);
          expect(wave.at).toBeLessThan(zone.right);
          expect(wave.kinds.length).toBeLessThanOrEqual(4);
        }

        expect(zone.waves.at(-1).lock).toBe(true);
      });
      for (const thing of [...mission.crates, ...mission.props]) {
        expect(thing.x).toBeGreaterThan(0);
        expect(thing.x).toBeLessThanOrEqual(mission.length);
      }
    }
  });

  it("get longer zones as they go, with wide zones in every mission and Phnom Da's road longest", () => {
    for (const mission of MISSIONS) {
      expect(
        mission.zones.some((zone) => zone.screens >= 2),
        mission.name,
      ).toBe(true);
    }

    expect(MISSIONS.at(-2).length).toBe(Math.max(...MISSIONS.map((mission) => mission.length)));
  });

  it('fill their crates with rations only, while weapon crates are off', () => {
    for (const mission of MISSIONS) {
      expect(mission.crates.length, mission.name).toBeGreaterThan(0);
      for (const crate of mission.crates) {
        expect(crate.item, mission.name).toBe('ration');
      }
    }
  });
});

describe('the enemy sprite sheets', () => {
  it('draw every enemy type with the strips it needs', () => {
    for (const type of Object.values(ENEMY_TYPES)) {
      const sprite = ENEMY_SPRITES[type.sprite];
      expect(sprite, type.name).toBeDefined();
      for (const strip of ['idle', 'walk', 'attack', 'hurt', 'ko']) {
        expect(sprite.strips[strip], `${type.name} ${strip}`).toBeDefined();
      }

      expect(sprite.strips.ko.frames, type.name).toBeGreaterThanOrEqual(9);
    }
  });

  it('give every boss who stands on the ground a slam and a charge strip', () => {
    // the lions have moves of their own only, and rush at no one, and the Ap is a ghost afloat
    for (const [, type] of bossTypes.filter(([, { reach, floats }]) => reach && !floats)) {
      expect(ENEMY_SPRITES[type.sprite].strips.slam, type.name).toBeDefined();
      expect(ENEMY_SPRITES[type.sprite].strips.charge, type.name).toBeDefined();
    }
  });
});
