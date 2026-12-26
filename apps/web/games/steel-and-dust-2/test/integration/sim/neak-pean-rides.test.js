import { describe, expect, it } from 'vitest';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { tick } from '../../../src/sim/tick.js';
import { stand } from '../../support/ride-game.js';
import { clearedZone, indexOf } from '../../support/river-crew.js';

// the longest that raiders coming aboard hold a ride up
const ABOARD = 600;
const RIDES = [
  ['pools', 'the hoist down into the Conduit'],
  ['conduit', 'the raft up to the island'],
];

function boarded(scene, partner) {
  const index = indexOf(scene);
  const { game, zone } = clearedZone(index, partner);

  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  heroesOf(game).forEach((hero, i) =>
    stand(game, hero, zone.exit.x + zone.exit.width / 2 - i * 20),
  );

  return { game, zone, index };
}

// a hero steps out from under a sack its shadow warns him of
function stepClear(game) {
  const { sack } = game.stage.exit ?? {};
  if (sack?.time === undefined) {
    return;
  }

  for (const hero of heroesOf(game).filter(({ x }) => Math.abs(x - sack.x) < 20)) {
    stand(game, hero, hero.x > sack.x ? sack.x + 24 : sack.x - 24);
  }
}

function rideOut({ game, zone }, dodge = stepClear) {
  const seen = new Set();
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    tick(game);
    dodge(game);
    game.fighters
      .filter((fighter) => fighter.side !== 'player')
      .forEach(({ kind }) => seen.add(kind));
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  }

  return seen;
}

describe.each(RIDES)('Neak Pean, out of the %s: %s', (scene) => {
  it.each([
    ['one hero', null],
    ['two heroes', 'ember'],
  ])('lands %s on level ground, unhurt', (_, partner) => {
    const aboard = boarded(scene, partner);
    const { game, zone, index } = aboard;
    const health = heroesOf(game).map((hero) => hero.hp);

    rideOut(aboard);

    const heroes = heroesOf(game);
    expect(game.stage.exit).toBeNull();
    expect(game.stage.zoneIndex).toBe(index + 1);
    expect(heroes).toHaveLength(partner ? 2 : 1);
    expect(heroes.map((hero) => hero.hp)).toEqual(health);

    const left = zone.exit.x + zone.exit.shift;
    const floors = new Set(heroes.map((hero) => floorAt(game.terrain, hero.x)));
    expect(floors.size).toBe(1);
    for (const hero of heroes) {
      expect(hero.y).toBe(floorAt(game.terrain, hero.x));
      expect(hero.airborne).toBe(false);
      expect(hero.x).toBeGreaterThanOrEqual(left);
      expect(hero.x).toBeLessThanOrEqual(left + zone.exit.width);
    }
  });
});

const raidersAboard = (game) => game.fighters.filter((fighter) => fighter.onRide).length;

describe('Neak Pean, raiders on the rides', () => {
  it('come aboard the hoist, two of them', () => {
    expect([...rideOut(boarded('pools', null))].sort()).toEqual(['diver', 'oarsman']);
  });

  it('jam the winch while they fight aboard, so it slips a notch at a time', () => {
    const { game } = boarded('pools', null);
    for (let i = 0; i < 600 && raidersAboard(game) === 0; i++) {
      tick(game);
    }

    const { every, slips } = game.stage.exit.jams;
    const before = game.stage.exit.time;
    for (let i = 0; i < every * 2; i++) {
      tick(game);
    }

    expect(raidersAboard(game)).toBeGreaterThan(0);
    expect(game.stage.exit.time - before).toBe(slips * 2);
  });

  it('let a sack fall on the deck after, that strikes whoever stays under it', () => {
    const aboard = boarded('pools', null);
    const [hero] = heroesOf(aboard.game);
    const health = hero.hp;

    rideOut(aboard, () => {});

    expect(hero.hp).toBeLessThan(health);
    expect(aboard.game.stage.exit).toBeNull();
    expect(hero.x).toBeGreaterThan(aboard.zone.exit.x + aboard.zone.exit.shift - 1);
  });

  it('come aboard the raft, a diver and then an oarsman, and the water lifts it on all the while', () => {
    const { game } = boarded('conduit', null);
    for (let i = 0; i < 300 && raidersAboard(game) === 0; i++) {
      tick(game);
    }

    const before = game.stage.exit.time;
    for (let i = 0; i < 30; i++) {
      tick(game);
    }

    expect(raidersAboard(game)).toBe(1);
    expect(game.stage.exit.time - before).toBe(30);
    expect([...rideOut(boarded('conduit', null))]).toEqual(['diver', 'oarsman']);
  });
});
