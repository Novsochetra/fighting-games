import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { FLOOD } from '../../../src/data/flood.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createFloods } from '../../../src/sim/stage/create-floods.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { addFloodRoad } from '../../support/flood-road.js';

// the widest water a hero's running jump and a raider's leap both clear
const JUMP_ACROSS = 64;

beforeAll(addFloodRoad);
afterAll(() => MISSIONS.pop());

// a lake keeps rules of its own: nobody walks its bed
const flooded = () =>
  MISSIONS.flatMap((mission) =>
    createFloods(mission)
      .filter(({ lake }) => !lake)
      .map((flood) => {
        const zone = mission.zones[flood.zone];

        return { mission, flood, zone, label: `${mission.name}, ${zone.label}` };
      }),
  );

// the way on is over ground no deeper than a wade, or a deck that is, or one that floats
function isFooting({ terrain }, x, level) {
  const decks = terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width);

  return (
    decks.some((deck) => deck.floats !== undefined || deck.y - level <= FLOOD.wade) ||
    (!waterAt(terrain, x) && groundAt(terrain, x) - level <= FLOOD.wade)
  );
}

function widestWater(mission, { from, to, level }) {
  let [widest, run] = [0, 0];
  for (let x = from; x <= to; x++) {
    run = isFooting(mission, x, level) ? 0 : run + 1;
    widest = Math.max(widest, run);
  }

  return widest;
}

describe('the flood of every zone that has one', () => {
  it('has a level for the start and after each wave, and only climbs until the last fight ends', () => {
    for (const { flood, zone, label } of flooded()) {
      expect(flood.levels, label).toHaveLength(zone.waves.length + 1);
      if (!zone.boss) {
        // still water may sink to the next zone's height once nobody fights in it
        const fought = flood.still ? flood.levels.slice(0, -1) : flood.levels;
        const climbing = [...fought].sort((one, two) => two - one);
        expect(fought, label).toEqual(climbing);
      }
    }
  });

  it('leaves the floor of every wave dry as the wave starts', () => {
    for (const { flood, label } of flooded()) {
      flood.floors.forEach((floor, i) => {
        const wave = `${label}, wave ${i + 1}`;
        expect(flood.levels[i] - floor, wave).toBeGreaterThanOrEqual(FLOOD.lip);
      });
    }
  });

  // at the level the wave's end brings, which is the most the water ever climbs in the wave
  it('never takes the way on: no drowned stretch from wave to wave is wider than a jump', () => {
    for (const { mission, flood, zone, label } of flooded()) {
      const stops = [...flood.places, zone.boss ? zone.right - 40 : flood.leave];
      flood.places.forEach((from, i) => {
        const water = widestWater(mission, { from, to: stops[i + 1], level: flood.levels[i + 1] });
        expect(water, `${label}, after wave ${i + 1}`).toBeLessThanOrEqual(JUMP_ACROSS);
      });
    }
  });

  it('keeps every ride, and the spot one sets the heroes down on, out of the water', () => {
    for (const { mission, flood, zone, label } of flooded()) {
      if (zone.exit) {
        const floor = groundAt(mission.terrain, zone.exit.x + zone.exit.width / 2);
        const last = flood.levels[flood.levels.length - 1];
        expect(floor - last, label).toBeLessThanOrEqual(FLOOD.ankle);
      }

      const before = mission.zones[flood.zone - 1]?.exit;
      if (before) {
        const landing = floorAt(mission.terrain, before.x + before.width / 2 + before.shift);
        expect(landing, label).toBeLessThanOrEqual(flood.levels[0]);
      }
    }
  });

  it('shows on the screen from the start', () => {
    for (const { flood, label } of flooded()) {
      expect(flood.levels[0], label).toBeLessThanOrEqual(GROUND_Y + 16);
    }
  });

  it('floats its decks on its own water, over it', () => {
    for (const { mission, flood, label } of flooded()) {
      const decks = mission.terrain.platforms.filter(
        ({ x, floats }) => floats !== undefined && x >= flood.from && x < flood.to,
      );
      for (const deck of decks) {
        expect(deck.y, label).toBe(flood.levels[0] - deck.floats);
      }
    }
  });
});
