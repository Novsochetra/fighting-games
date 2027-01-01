import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

const ambushesIn = (mission) =>
  mission.zones
    .flatMap((zone) => zone.waves.filter((wave) => wave.ambush))
    .map((wave) => [mission.name, wave.ambush]);

describe('the ambushes of the twenty-eight missions', () => {
  it('ambush from overhead on every road with trees or towers to wait on, out of the sand on the desert ones, by boat on the lake, the old canal and the baray, out of the flood and the pools of Neak Pean, from behind cover on the roads from the jungle pyramid on, all three on the way to Preah Khan, from cover and off the moat at Banteay Chhmar, from cover and out of a berth on Phnom Banan, and out of the trees and the moat at Banteay Srei', () => {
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
      // the edge, the gallop, the causeway, the pools and the conduit, zone by zone
      ...[
        ...['surface', 'hide', 'surface'],
        ...['boat', 'boat', 'boat'],
        ...['surface', 'hide', 'hide'],
        ...['surface', 'hide', 'surface'],
        ...['surface', 'hide', 'surface'],
      ].map((ambush) => ['Neak Pean', ambush]),
      ['Preah Khan', 'hide'],
      ['Preah Khan', 'burrow'],
      ['Preah Khan', 'hide'],
      ...Array(8).fill(['Preah Khan', 'boat']),
      ...Array(4).fill(['Preah Khan', 'hide']),
      ['Preah Khan', 'boat'],
      ...Array(4).fill(['Banteay Chhmar', 'hide']),
      ...Array(2).fill(['Banteay Chhmar', 'boat']),
      ...Array(6).fill(['Banteay Chhmar', 'hide']),
      // the riverbank, the bridge, the stair, the shrine cave and the deep
      ...['hide', 'berth', 'hide', 'hide', 'hide', 'hide'].map((ambush) => ['Phnom Banan', ambush]),
      // the new Banteay Srei: out of the moat's leaning tree, up out of its water, and out of the
      // flowering tree of the courts
      ...['drop', 'surface', 'drop'].map((ambush) => ['Banteay Srei', ambush]),
    ]);
  });

  it('drop raiders only on roads whose painting gives them a canopy, perches or a tree of the zone to wait in', () => {
    const isTree = ({ name }) => name.endsWith('-tree');
    const hasTree = (zone, { scenes }) =>
      [...(zone.tiles?.dress ?? []), ...(scenes?.[zone.scene]?.layers ?? [])].some(isTree);

    for (const mission of MISSIONS) {
      const backdrop = PAINTED_BACKDROPS[mission.theme];
      const bare = mission.zones
        .filter((zone) => zone.waves.some((wave) => wave.ambush === 'drop'))
        .filter((zone) => !(backdrop.canopy || backdrop.perches || hasTree(zone, backdrop)));

      expect(bare, mission.name).toEqual([]);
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
});
