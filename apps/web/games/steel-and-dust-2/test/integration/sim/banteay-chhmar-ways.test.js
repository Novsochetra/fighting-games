import { describe, expect, it } from 'vitest';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { gridOf } from '../../../src/data/missions/specs/27-banteay-chhmar-grid.js';
import { riseOf, routeGame, startAt, step } from '../../support/route-walker.js';
import { press, release } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const indexOf = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const PADS = { baray: 4, causeway: 8, gallery: 0, yard: 4, heart: 8 };
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

function walkOn(game, to) {
  const { player: hero } = game;
  const side = to > hero.x ? 1 : -1;
  const direction = side > 0 ? 'right' : 'left';
  const rises = [];

  press(game, direction);
  for (let i = 0; i < 1500 && side * (to - hero.x) > 0; i++) {
    const ahead = floorBelow(game.terrain, hero.x + side * LOOK_AHEAD, hero.y - JUMP_UP);
    const jumps = Math.abs(hero.y - ahead) > STEP_UP && !hero.airborne;
    game.input.pressed.jump = jumps;
    game.input.held.jump = jumps;
    step(game);
    rises.push(riseOf(hero));
  }

  release(game, direction);

  return { arrived: side * (to - hero.x) <= 0, lowest: Math.min(...rises) };
}

// where the upper way is come to, where the lower one is stood in and where both end, in blocks of
// the zone's own grid, and the lowest rise of each
const TWO_WAYS = [
  { place: "the old channel's keel", scene: 'baray', over: [22.5, 40], under: [23, -16], end: 34 },
  { place: 'the timber bridge', scene: 'baray', over: [35, 56], under: [42, 8], end: 48 },
  { place: 'the bogged carts', scene: 'baray', over: [64.5, 40], under: [65, 8], end: 70.8 },
  { place: 'the spillway', scene: 'causeway', over: [21, 48], under: [24.5, 8], end: 42 },
  { place: 'the corbel vault', scene: 'gallery', over: [12, 88], under: [6, 32], end: 18 },
  { place: 'the cutting stage', scene: 'gallery', over: [28, 80], under: [30.5, 16], end: 39.5 },
  { place: 'the sunken bay', scene: 'gallery', over: [46.5, 32], under: [47.5, 0], end: 54 },
  { place: 'the sorted stacks', scene: 'yard', over: [23, 24], under: [25.5, 16], end: 33.5 },
  { place: 'the second stacks', scene: 'yard', over: [34.5, 24], under: [33, 16], end: 38.8 },
  { place: 'the fallen hall', scene: 'heart', over: [17, 64], under: [20, 16], end: 31 },
  { place: 'the bridge of shields', scene: 'heart', over: [61, 32], under: [63, 8], end: 70.8 },
];

function walkFrom(scene, from, to, onDeck) {
  const { game, zone } = routeGame('banteayChhmar', indexOf(scene));
  const { at } = gridOf(PADS[scene]);
  startAt(game, zone.left + at(from), { onDeck });

  return { ...walkOn(game, zone.left + at(to)), hero: game.player };
}

describe('a place on the way through Banteay Chhmar with two ways', () => {
  it.each(TWO_WAYS)('$place is crossed over', ({ scene, over: [from, rise], end }) => {
    const { arrived, lowest, hero } = walkFrom(scene, from, end, true);

    expect(arrived).toBe(true);
    expect(lowest).toBeGreaterThanOrEqual(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });

  it.each(TWO_WAYS)('$place is crossed under', ({ scene, under: [from, rise], end }) => {
    const { arrived, lowest, hero } = walkFrom(scene, from, end, false);

    expect(arrived).toBe(true);
    expect(lowest).toBe(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });

  it.each(Object.keys(PADS))('lets a hero walk back through the %s, unhurt', (scene) => {
    const last = scene === 'gallery' ? 95 : 71;
    const { arrived, hero } = walkFrom(scene, last, 1, false);

    expect(arrived).toBe(true);
    expect(hero.hp).toBe(hero.maxHp);
  });
});

describe('the boat over the moat of Banteay Chhmar', () => {
  const lake = mission.terrain.water.find((span) => span.lake);
  const aboard = () => {
    const { game } = routeGame('banteayChhmar', indexOf('moat'));
    startAt(game, lake.from - 10);
    const deck = game.boats.find((boat) => !boat.raiders);
    // she is out on the moat until the causeway is won, then comes in to the quay
    for (let i = 0; i < 600 && deck.stage !== 'moored'; i++) {
      step(game);
    }

    Object.assign(game.player, { x: deck.x + deck.width / 2, y: deck.y, airborne: false });

    return game;
  };

  it('carries the heroes to the water gate, dry, in under a minute with nobody to fight', () => {
    const game = aboard();
    const boat = game.boats.find((one) => !one.raiders);
    let ticks = 0;
    while (boat.x < boat.mooring && ticks < 3600) {
      step(game);
      ticks++;
    }

    expect(ticks / 60).toBeGreaterThan(15);
    expect(ticks / 60).toBeLessThan(60);
    expect(boat.x + boat.width).toBe(lake.to);
    expect(game.player.x).toBeGreaterThan(boat.x);
    expect(game.player.y).toBe(boat.y);
  });

  it('lets him walk off it into the wall', () => {
    const game = aboard();
    step(game, 3600);
    const { arrived } = walkOn(game, mission.zones[indexOf('moat')].right - 10);

    expect(arrived).toBe(true);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('is come up to by raiders from both ends out on the water', () => {
    const game = aboard();
    // the first hold is still too near the quay for a boat from behind
    step(game, 900);
    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    launchRaiderBoat(game, { kind: 'knife', side: 1 });

    expect(game.boats.filter((boat) => boat.raiders)).toHaveLength(2);
  });
});
