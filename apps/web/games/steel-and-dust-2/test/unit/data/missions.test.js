import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { VIEW_WIDTH } from '../../../src/config.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { RELEASED } from '../../../src/data/missions/road.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';

const FIRST_SEQUEL_ROAD = 12;

const kindsIn = (mission) =>
  mission.zones.flatMap((zone) =>
    zone.waves.flatMap(({ kinds, standing = [] }) => [
      ...kinds,
      ...standing.map(({ kind }) => kind),
    ]),
  );
const allKinds = new Set(MISSIONS.flatMap(kindsIn));
// the second body of a boss of two is his own road's too, though no wave names it
const twins = new Set(Object.values(ENEMY_TYPES).flatMap((type) => type.twin ?? []));
const bossTypes = Object.entries(ENEMY_TYPES).filter(
  ([kind, type]) => type.boss && !twins.has(kind),
);

const BAYON = MISSIONS.findIndex((mission) => mission.theme === 'bayon');

describe('the twenty-seven missions', () => {
  it('are twenty-seven, each with a theme of its own that exists, and no two that players have share a name', () => {
    expect(MISSIONS).toHaveLength(27);
    expect(new Set(MISSIONS.map((mission) => mission.theme)).size).toBe(27);
    const names = MISSIONS.filter(({ theme }) => RELEASED.includes(theme)).map(({ name }) => name);
    expect(new Set(names).size).toBe(RELEASED.length);
    for (const mission of MISSIONS) {
      expect(PAINTED_THEMES[mission.theme], mission.name).toBeDefined();
    }
  });

  it('walk through the six forests from sunrise to night, out into the desert, to the temples, across the lake, up the holy mountain, into Ta Prohm, up the cliff to the mountain temple, up the jungle pyramid, into the fog on Bokor, over to the island of Koh Rong, through the flood to Phnom Da, up through the brick city, across the moat into Beng Mealea, over the baray to Neak Pean, over a dry lake to Preah Khan, up to Banteay Chhmar under the eclipse, up the hill of Phnom Banan and back to Banteay Srei at dawn', () => {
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
      'phnomDa',
      'samborPreiKuk',
      'bengMealea',
      'neakPean',
      'preahKhan',
      'banteayChhmar',
      'phnomBanan',
      'banteaySreiDawn',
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

  // the Steel & Dust 2 roads go on from where the road before them ended; Preah Vihear ends in open
  // air at the cliff's edge, so Koh Ker opens on a building of its own;
  // Phnom Da opens on the hall of a road since taken out, Banteay Srei at a village's gate, Phnom
  // Kulen's trail at its own gate, and Ta Prohm at its own, as players reach it from the Tonle Sap
  const OWN_ENTRY = {
    phnomKulen: 'phnomKulenEntryDoorOut',
    kohKer: 'kohKerEntryDoorOut',
    phnomDa: 'banteaySreiDoorOut',
    banteaySreiDawn: 'banteaySreiVillageDoorOut',
    tonleSap: 'stiltGateOut',
    taProhm: 'taProhmGateOut',
  };

  it("start on their own door turned round, the sequel's on the last road's way out", () => {
    for (const mission of MISSIONS) {
      const before = MISSIONS[mission.index - 1]?.endWall;
      const lastWayOut = PROP_SPRITES[before]?.doorway ? `${before}Out` : `${before}Broken`;
      const sequel = mission.index >= FIRST_SEQUEL_ROAD;
      const wayIn = OWN_ENTRY[mission.theme] ?? lastWayOut;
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
      'pressureKing',
      'prismHunter',
      'siegeBrute',
      'khleng',
      'thmor',
      'lamplighter',
      'yutthka',
      'yeak',
      'singha',
      'ap',
      'falseNaga',
      'krut',
      'hiveTitan',
      'warden',
      'tyrant',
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

  it('get longer zones as they go, with wide zones in every mission and the brick city longest', () => {
    for (const mission of MISSIONS) {
      expect(
        mission.zones.some((zone) => zone.screens >= 2),
        mission.name,
      ).toBe(true);
    }

    const longest = MISSIONS.find((mission) => mission.theme === 'samborPreiKuk');
    expect(longest.length).toBe(Math.max(...MISSIONS.map((mission) => mission.length)));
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
