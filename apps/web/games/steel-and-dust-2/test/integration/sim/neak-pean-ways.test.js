import { describe, expect, it } from 'vitest';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { createGallopGame } from '../../support/gallop-game.js';
import { indexOf, jumpIsDue } from '../../support/river-crew.js';
import { riseOf, routeGame, startAt, step } from '../../support/route-walker.js';
import { press, release } from '../../support/test-game.js';

function walkOn(game, to) {
  const { player: hero } = game;
  const rises = [];
  press(game, 'right');
  for (let i = 0; i < 1500 && hero.x < to; i++) {
    const jumps = jumpIsDue(game);
    game.input.pressed.jump = jumps;
    game.input.held.jump = jumps;
    step(game);
    rises.push(riseOf(hero));
  }

  release(game, 'right');

  return { reached: hero.x, lowest: Math.min(...rises), highest: Math.max(...rises) };
}

// `over` and `under` are [where that way is walked from, its lowest rise over the road]; that place
// and the `end` of both ways are offsets from the zone's left wall
const TWO_WAYS = [
  { place: 'the broken sluice', scene: 'edge', over: [284, 48], under: [404, 0], end: 514 },
  { place: 'the stepping pillars', scene: 'causeway', over: [292, 48], under: [340, 0], end: 510 },
  { place: 'the boardwalk', scene: 'causeway', over: [640, 48], under: [732, 8], end: 900 },
  { place: 'the emptied pool', scene: 'pools', over: [440, 64], under: [520, 0], end: 700 },
  { place: 'the sump', scene: 'conduit', over: [290, 32], under: [340, 0], end: 500 },
];

function walkFrom(scene, from, end) {
  const { game, zone } = routeGame('neakPean', indexOf(scene));
  startAt(game, zone.left + from);
  const walk = walkOn(game, zone.left + end);

  return { ...walk, reached: walk.reached - zone.left, hero: game.player };
}

describe('a place on the way through Neak Pean with two ways', () => {
  it.each(TWO_WAYS)('$place is crossed over', ({ scene, over: [from, rise], end }) => {
    const { reached, lowest, hero } = walkFrom(scene, from, end);

    expect(reached).toBeGreaterThanOrEqual(end);
    expect(lowest).toBeGreaterThanOrEqual(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });

  it.each(TWO_WAYS)('$place is crossed under', ({ scene, under: [from, rise], end }) => {
    const { reached, lowest, hero } = walkFrom(scene, from, end);

    expect(reached).toBeGreaterThanOrEqual(end);
    expect(lowest).toBe(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });
});

describe('the raft over the baray', () => {
  it('carries the heroes to the island, dry, in under a minute with nobody to fight, and stops there', () => {
    const game = createGallopGame();
    const raft = game.boats.find((boat) => !boat.raiders);
    let ticks = 0;
    while (raft.x < raft.mooring && ticks < 3600) {
      step(game);
      ticks++;
    }

    expect(ticks / 60).toBeGreaterThan(15);
    expect(ticks / 60).toBeLessThan(60);
    expect(raft.x + raft.width).toBe(game.gallop.lake.to);
    expect(game.player.x).toBeGreaterThan(raft.x);
    expect(game.player.y).toBe(raft.y);
  });

  it('is come up to by raiders from both ends out on the water', () => {
    const game = createGallopGame();
    // the first hold is still too near the jetty for a boat from behind
    step(game, 900);
    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    launchRaiderBoat(game, { kind: 'knife', side: 1 });

    expect(game.boats.filter((boat) => boat.raiders)).toHaveLength(2);
  });
});
