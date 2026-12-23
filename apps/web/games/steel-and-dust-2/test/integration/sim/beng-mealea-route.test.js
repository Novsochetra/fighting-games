import { describe, expect, it } from 'vitest';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { decksOutOfReach } from '../../support/beng-mealea-decks.js';
import {
  BENG_MEALEA,
  clearedZone,
  rideOut,
  walkZone,
  zoneOf,
} from '../../support/beng-mealea-route.js';
import { stand } from '../../support/ride-game.js';

const DOOR_RUN = 120;
const RISE = (y) => 184 - y;
const WALKS = [
  ['the Naga Causeway, over both breaches to the stage', 'causeway', { from: 20, to: 1040 }],
  ['the Rubble Field, over the old spans and up the scaffold', 'field', { from: 24, to: 1140 }],
  ['the Gallery Roofs, over the fallen bays to the cracked ridge', 'roofs', { from: 20, to: 1000 }],
  [
    'the Passages, through the water and the squeeze to the hoist',
    'passages',
    { from: 60, to: 1000 },
  ],
];

function crossing() {
  const { game, zone } = clearedZone('crossing');
  const raft = game.boats.find((boat) => boat.kind === 'bmRaft');
  stand(game, game.player, raft.x + raft.width / 2);
  game.player.y = raft.y;
  game.camera.x = game.player.x - 160;
  const from = raft.x;

  let ticks = 0;
  for (; raft.x < raft.mooring && ticks < 1500; ticks++) {
    game.fighters = [game.player];
    game.lakeRaid.logs = [];
    tick(game);
  }

  return { game, zone, raft, from, ticks };
}

const BLOCK = 16;
const { terrain, breakables, crates, fences, covers } = BENG_MEALEA;
const spansOver = (list, x) => list.some((one) => x >= one.x && x < one.x + one.width);

// what makes a stretch more than bare floor, a block at a time: a deck over it, a hollow under it, a
// thing that stands on it or an old span that gives way
function isBare({ tiles }, x) {
  const things = [...breakables, ...crates, ...fences, ...covers, ...BENG_MEALEA.fallingPlanks];
  const isHollow = tiles.hollows.some(({ from, to }) => x >= from && x < to);
  const isUnderThing = things.some((thing) => Math.abs(thing.x - x) <= BLOCK);

  return !isHollow && !isUnderThing && !spansOver(terrain.platforms, x);
}

function bareStretches(zone) {
  const found = [];
  let from = zone.left;
  for (let x = zone.left; x < zone.right; x += BLOCK / 2) {
    if (groundAt(terrain, x) !== groundAt(terrain, from) || !isBare(zone, x)) {
      from = x;
    } else if (x - from === BLOCK * 9) {
      found.push(`${zone.label}, from ${from - zone.left}`);
    }
  }

  return found;
}

describe('Beng Mealea', () => {
  it.each(WALKS)('is walked across %s by its upper road, unhurt', (_, scene, way) => {
    const { game, reached } = walkZone(scene, way);

    expect(reached).toBeGreaterThanOrEqual(way.to);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  // no deck over his head used: whoever goes by the old floor still gets on
  it.each(WALKS)('is walked across %s by its low road too', (_, scene, way) => {
    const { reached } = walkZone(scene, { ...way, low: true });

    expect(reached).toBeGreaterThanOrEqual(way.to);
  });

  // the crossing's decks are jumped to off the raft (beng-mealea-crossing.test.js)
  it.each(['causeway', 'field', 'roofs', 'passages', 'sanctuary'])(
    'has no deck in the %s its hero cannot get onto with a jump of his own',
    (scene) => {
      expect(decksOutOfReach(scene)).toEqual([]);
    },
  );

  it('has two roads in the field and on the roofs, one over the other', () => {
    for (const [, scene, way] of WALKS.filter(([, name]) => ['field', 'roofs'].includes(name))) {
      const upper = [...walkZone(scene, way).heights].map(RISE);
      const low = [...walkZone(scene, { ...way, low: true }).heights].map(RISE);

      expect(Math.max(...upper), scene).toBeGreaterThanOrEqual(64);
      expect(Math.min(...low), scene).toBeLessThanOrEqual(0);
    }
  });

  it('is crossed on the raft, from one stage to the other, with the hero on it', () => {
    const { game, raft, from, ticks } = crossing();
    const [lake] = game.terrain.water.filter((span) => span.lake);

    expect(from).toBe(lake.from);
    expect(raft.x + raft.width).toBe(lake.to);
    expect(ticks / 60).toBeGreaterThan(10);
    expect(ticks / 60).toBeLessThan(16);
    expect(game.player.y).toBe(raft.y);
    expect(game.player.x).toBeGreaterThan(raft.x);
    expect(waterAt(game.terrain, lake.to)).toBeNull();
  });

  it.each([
    ['the ridge that gives way', 'roofs', 'passages'],
    ['the block hoist', 'passages', 'sanctuary'],
  ])('carries the heroes on %s, nobody hurt on the way', (_, scene, next) => {
    const { game, zone, hp } = rideOut(scene);
    const { exit } = zone;
    const landing = new Set();
    for (let x = exit.x + exit.shift; x < exit.x + exit.shift + exit.width; x++) {
      landing.add(floorAt(BENG_MEALEA.terrain, x));
    }

    expect(game.stage.zoneIndex).toBe(zoneOf(next));
    expect(game.player.hp).toBe(hp);
    expect(landing.size).toBe(1);
  });

  it('lets two raiders cut in on the hoist, and nobody on the fall', () => {
    expect([...rideOut('roofs').kinds]).toEqual([]);
    expect([...rideOut('passages').kinds].sort()).toEqual(['knife', 'shield']);
  });

  it('has no stretch of ground longer than nine blocks with nothing over it, under it or on it', () => {
    const long = BENG_MEALEA.zones
      .filter(({ lake, boss }) => !lake && !boss)
      .flatMap(bareStretches);

    expect(long).toEqual([]);
  });

  it('is never a flat walk: every zone but the crossing has four heights, the court three', () => {
    for (const zone of BENG_MEALEA.zones.filter(({ lake }) => !lake)) {
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        if (!waterAt(BENG_MEALEA.terrain, x)) {
          heights.add(groundAt(BENG_MEALEA.terrain, x));
        }
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(zone.boss ? 3 : 4);
    }
  });

  it('ends in the court with the Ap, its door on one flat line', () => {
    const doorGround = new Set();
    for (let x = BENG_MEALEA.length - DOOR_RUN / 2; x <= BENG_MEALEA.length; x++) {
      doorGround.add(groundAt(BENG_MEALEA.terrain, x));
    }

    expect(BENG_MEALEA.zones.at(-1).boss).toBe(BENG_MEALEA.boss);
    expect(doorGround.size).toBe(1);
    expect(BENG_MEALEA.props.at(-1).kind).toBe(BENG_MEALEA.endWall);
  });
});
