import { describe, expect, it } from 'vitest';
import { layoutMission } from '../../../src/data/missions/layout.js';

const zone = { screens: 1, waves: [['grunt']] };
const SPEC = {
  name: 'Test Road',
  theme: 'pineRidge',
  boss: 'khan',
  reinforcements: ['grunt'],
  crates: ['ration'],
  endWall: 'poolDoor',
  zones: [{ ...zone, ambience: { rain: 0.5, thunder: 900 } }, zone],
};

describe("a zone's weather sound", () => {
  it('comes with the zone that names it, and no other zone has one', () => {
    const { zones } = layoutMission(SPEC, 4);

    expect(zones[0].ambience).toEqual({ rain: 0.5, thunder: 900 });
    expect(zones[1]).not.toHaveProperty('ambience');
  });
});
