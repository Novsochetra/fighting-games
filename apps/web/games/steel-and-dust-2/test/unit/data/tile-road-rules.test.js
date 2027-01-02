import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { PLATFORM_SPRITES } from '../../../src/data/platform-sprites.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { STEP_UP, groundAt, waterAt } from '../../../src/sim/stage/terrain.js';

// a road built of tiles is laid on a grid of 16 px blocks with 8 px treads, rises in steps a hero
// jumps, and fights only on runs wide enough to fight on
const TILE_ROADS = MISSIONS.filter((mission) => mission.zones.some((zone) => zone.tiles));
const FIGHT_RUN = 112;
// the hero's jump peaks 56 px up; a deck no higher than that over the ground beside it is reached
const JUMP = 56;
const REACH = 48;
const ZONE_PAD = 40;

const heightsBetween = (mission, from, to) =>
  Array.from({ length: to - from + 1 }, (_, i) => groundAt(mission.terrain, from + i));

function levelRunAround(mission, x) {
  const y = groundAt(mission.terrain, x);
  const level = (spot) => groundAt(mission.terrain, spot) === y && !waterAt(mission.terrain, spot);

  let from = x;
  while (level(from - 1) && x - from < FIGHT_RUN) {
    from--;
  }

  let to = x;
  while (level(to + 1) && to - x < FIGHT_RUN) {
    to++;
  }

  return to - from + 1;
}

// over a lake he comes by on a boat of the convoy: its deck and the roofs over it
function sailsBy(mission, deck) {
  const lake = mission.terrain.water.find(
    (span) => span.lake && deck.x > span.from && deck.x + deck.width < span.to,
  );
  const boats = lake ? mission.boats.filter(({ x }) => x >= lake.from && x < lake.to) : [];

  return boats.flatMap(({ y, kind }) =>
    [0, ...(BOAT_KINDS[kind].roofs ?? []).map(([, , rise]) => rise)].map((rise) => y - rise),
  );
}

// the highest footing within reach of a deck's ends: the ground there, a boat that sails by, or a
// lower deck beside it, a deck of planks that give way among them
function highestBeside(mission, deck, leftOut = []) {
  const { terrain } = mission;
  const ground = [deck.x - REACH, deck.x + deck.width + REACH, deck.x].map((x) =>
    groundAt(terrain, x),
  );

  const planks = (mission.fallingPlanks ?? []).map(({ x, y, width = 64 }) => ({
    x: x - width / 2,
    y,
    width,
  }));
  const near = (other) =>
    other !== deck &&
    !leftOut.includes(other) &&
    other.y > deck.y &&
    other.x < deck.x + deck.width + REACH &&
    other.x + other.width > deck.x - REACH;
  const decks = [...terrain.platforms, ...planks].filter(near);

  return Math.min(...ground, ...sailsBy(mission, deck), ...decks.map((other) => other.y));
}

// a deck that dips beside a higher one is stepped down onto, when that one is reached without it
const isSteppedDownTo = (mission, deck) =>
  mission.terrain.platforms.some(
    (other) =>
      other.y < deck.y &&
      other.x <= deck.x + deck.width &&
      other.x + other.width >= deck.x &&
      highestBeside(mission, other, [deck]) - other.y <= JUMP,
  );

const stepsOn = (one, other) =>
  one.tread &&
  other.tread &&
  Math.abs(one.y - other.y) <= STEP_UP &&
  other.x <= one.x + one.width &&
  other.x + other.width >= one.x;

// short decks side by side that feet step along (`tread`), as over the back of a rock: the run is
// reached where one of them is, from a footing outside it
function runOf({ terrain }, deck) {
  const run = [deck];
  for (const one of run) {
    run.push(...terrain.platforms.filter((other) => !run.includes(other) && stepsOn(one, other)));
  }

  return run;
}

const isReachedAlong = (mission, deck) => {
  const run = runOf(mission, deck);

  return run.some((one) => highestBeside(mission, one, run) - one.y <= JUMP);
};

// the zones walked on foot, without the road a ride carries the heroes over
function walkedSpans(mission) {
  return mission.zones.map((zone, index) => ({
    zone,
    from: mission.zones[index - 1]?.exit ? zone.left : zone.left - ZONE_PAD,
    to: zone.exit ? zone.right : zone.right + ZONE_PAD,
  }));
}

describe.skipIf(!TILE_ROADS.length)('the terrain of every road built of tiles', () => {
  it('stands every surface on the block grid, a whole block or a tread off the road', () => {
    for (const mission of TILE_ROADS) {
      for (const { from, to } of walkedSpans(mission)) {
        heightsBetween(mission, from, to).forEach((y, i) => {
          const label = `${mission.name} at ${from + i}`;
          if (!waterAt(mission.terrain, from + i)) {
            expect(Math.abs((GROUND_Y - y) % STEP_UP), label).toBe(0);
          }
        });
      }
    }
  });

  // a zone's last wave locks the screen, so the fight it starts stays where it starts; on a lake it
  // is fought on a boat's deck
  it('starts every lock wave on a level run wide enough to fight on', () => {
    for (const mission of TILE_ROADS) {
      for (const zone of mission.zones.filter(({ boss, lake }) => !boss && !lake)) {
        for (const wave of zone.waves.filter(({ lock }) => lock)) {
          const label = `${mission.name} ${zone.label} wave at ${wave.at}`;
          expect(levelRunAround(mission, wave.at), label).toBeGreaterThanOrEqual(FIGHT_RUN);
        }
      }
    }
  });

  // a boss arena may step down from the road into it and end on a wall, but the fight is on the flat
  it('fights every boss on a level floor across most of its screen', () => {
    for (const mission of TILE_ROADS) {
      for (const zone of mission.zones.filter(({ boss }) => boss)) {
        const middle = (zone.left + zone.right) / 2;
        expect(
          levelRunAround(mission, middle),
          `${mission.name} ${zone.label}`,
        ).toBeGreaterThanOrEqual(FIGHT_RUN);
      }
    }
  });

  // a deck may be drawn from the kit, a platform sprite, the road's own `decks`, or be the deck of
  // a set piece of the same kind (a fallen trunk)
  it('builds its decks from the kit or a picture, within a jump of the ground beside them', () => {
    for (const mission of TILE_ROADS) {
      for (const deck of mission.terrain.platforms) {
        const label = `${mission.name} ${deck.kind} at ${deck.x}`;
        // one that is painted in the scene (`bare`) is as long as its picture
        if (deck.bare) {
          expect(deck.width, label).toBeGreaterThan(0);
        } else if (deck.kind === 'tile') {
          expect(deck.width % (STEP_UP * 2), label).toBe(0);
        } else {
          const decks = PAINTED_BACKDROPS[mission.theme].decks ?? {};
          const drawn = PLATFORM_SPRITES[deck.kind] ?? decks[deck.kind] ?? PROP_SPRITES[deck.kind];

          expect(drawn, label).toBeDefined();
        }

        if (!isSteppedDownTo(mission, deck) && !isReachedAlong(mission, deck)) {
          expect(highestBeside(mission, deck) - deck.y, label).toBeLessThanOrEqual(JUMP);
        }
      }
    }
  });
});
