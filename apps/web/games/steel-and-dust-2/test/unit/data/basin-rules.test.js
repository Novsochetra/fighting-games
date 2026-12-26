import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { withBasins } from '../../../src/data/missions/basins.js';
import { surfaceAt } from '../../../src/data/missions/floods.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { waterAt } from '../../../src/data/missions/moats.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { createFloods } from '../../../src/sim/stage/create-floods.js';
import { addBasinRoad } from '../../support/basin-road.js';

// where a basin runs over, its bed comes up to within this of its level first
const SILL = 8;
const BLOCK = 16;

beforeAll(addBasinRoad);
afterAll(() => MISSIONS.pop());

const everyBasin = () =>
  MISSIONS.flatMap((mission) => {
    const floods = withBasins(mission, createFloods(mission));

    return floods
      .filter(({ basin }) => basin)
      .map((basin) => {
        const zone = mission.zones[basin.zone];

        return { mission, floods, basin, zone, label: `${mission.name}, ${zone.label}` };
      });
  });

const bedAt = (terrain, x) => (waterAt(terrain, x) ? Infinity : groundAt(terrain, x));

describe('the basins of every zone that has them', () => {
  it('have one level, or one for the start and one after each wave', () => {
    for (const mission of MISSIONS) {
      for (const { flood, waves, label } of mission.zones.filter((zone) => zone.flood?.basins)) {
        for (const { levels } of flood.basins) {
          expect([1, waves.length + 1], `${mission.name}, ${label}`).toContain(levels.length);
        }
      }
    }
  });

  // no upright edge of water stands in the open
  it('end against a wall, level with the water beside them, or on a sill they run over', () => {
    for (const { mission, floods, basin, label } of everyBasin()) {
      const ends = [
        [basin.from, basin.from - 1],
        [basin.to - 1, basin.to],
      ];
      for (const [inside, outside] of ends) {
        for (const level of basin.levels.filter((row) => row < basin.bed)) {
          const terrain = { ...mission.terrain, floods };
          const isWall = bedAt(terrain, outside) <= level;
          const isLevel = surfaceAt(terrain, outside) === level;
          const isSill = bedAt(terrain, inside) - level <= SILL;
          expect(isWall || isLevel || isSill, `${label} at ${outside}`).toBe(true);
        }
      }
    }
  });

  // one whose fall is part of a picture ends at that picture's own pillars
  it('lie on the blocks their walls are drawn in', () => {
    const between = everyBasin().filter(({ basin }) => basin.falls !== false);
    for (const { basin, floods, label } of between) {
      const own = floods.find((flood) => !flood.basin && flood.zone === basin.zone);
      const ends = [basin.from, basin.to].filter((x) => x !== own?.from && x !== own?.to);
      expect(
        ends.map((x) => x % BLOCK),
        label,
      ).toEqual(ends.map(() => 0));
    }
  });

  it('do not lie over each other', () => {
    for (const { floods, basin, label } of everyBasin()) {
      const others = floods.filter((flood) => flood.basin && flood !== basin);
      const over = others.filter(({ from, to }) => from < basin.to && to > basin.from);
      expect(over, label).toEqual([]);
    }
  });

  it('drown nobody who still has to fight on their floor', () => {
    for (const { mission, basin, zone, label } of everyBasin()) {
      zone.waves.forEach(({ at }, i) => {
        if (at >= basin.from && at < basin.to) {
          const { terrain } = mission;
          const decks = terrain.platforms.filter(({ x, width }) => at >= x && at <= x + width);
          const floors = [bedAt(terrain, at), ...decks.map(({ y }) => y)];
          const deepest = Math.min(...floors) - basin.levels[i];
          expect(deepest, `${label}, wave ${i + 1}`).toBeLessThanOrEqual(FLOOD.ankle);
        }
      });
    }
  });
});
