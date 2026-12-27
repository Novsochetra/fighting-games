import { describe, expect, it } from 'vitest';
import { DECK_DEVIL } from '../../../src/data/deck-devils.js';
import { layoutDeckDevils } from '../../../src/data/missions/deck-devils-layout.js';
import { raiseDeckDevils, updateDeckDevils } from '../../../src/sim/hazards/deck-devils.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { BED, RIDE, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

const ZONE = RIDE.zones[BED];

function aboard(dx = 52) {
  const { game, boat, sounds } = rideGame(BED);
  boat.x += 520;
  Object.assign(game.player, { x: boat.x + dx, y: boat.y, invincible: 0 });
  game.camera.x = game.player.x - 161;
  game.fighters = [game.player];

  return { game, boat, sounds };
}

const devilAt = (game, boat, over) => {
  const devil = { ...ZONE.dustDevils[0], x: boat.x + 140, y: boat.y, time: 60, spent: null };
  game.lakeRaid.devils = [Object.assign(devil, { struck: [], ...over })];

  return game.lakeRaid.devils[0];
};

function run(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    updateDeckDevils(game);
    each();
  }
}

describe('a dust devil that crosses the deck', () => {
  it('is laid out from its zone with the numbers it leaves out', () => {
    expect(layoutDeckDevils([{ at: 608 }, { at: 90, drift: -1.2, damage: 0 }], 1000)).toEqual([
      { at: 1608, drift: DECK_DEVIL.speed, pull: DECK_DEVIL.pull, damage: DECK_DEVIL.hit.damage },
      { at: 1090, drift: -1.2, pull: DECK_DEVIL.pull, damage: 0 },
    ]);
  });

  it('sets out once, from beyond the screen, as the lead hero comes to its place', () => {
    const { game, sounds } = aboard();
    raiseDeckDevils(game, { dustDevils: [{ ...ZONE.dustDevils[0], at: game.player.x + 1 }] });
    expect(game.lakeRaid.devils).toEqual([]);

    raiseDeckDevils(game, ZONE);
    raiseDeckDevils(game, ZONE);
    expect(game.lakeRaid.devils).toHaveLength(1);
    expect(game.lakeRaid.devils[0].x).toBeGreaterThan(game.camera.x + 384);
    expect(sounds).toEqual(['gust']);
  });

  it('draws a hero near it but never off the end of the deck', () => {
    const { game, boat } = aboard(100);
    devilAt(game, boat, { x: boat.x + 150, drift: 0, damage: 0 });
    run(game, 100);

    expect(game.player.x).toBeGreaterThan(boat.x + 101);
    expect(game.player.x).toBeLessThanOrEqual(boat.x + boat.width);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('throws a hero who stands in its way back over the deck once, and is spent', () => {
    const { game, boat } = aboard();
    const devil = devilAt(game, boat, { x: boat.x + 80 });
    run(game, 20);

    expect(game.player.hp).toBe(game.player.maxHp - DECK_DEVIL.hit.damage);
    expect(game.player.vx).toBeLessThan(0);
    expect(devil.spent).not.toBeNull();
    run(game, DECK_DEVIL.grow + 2);
    expect(game.lakeRaid.devils).toEqual([]);
  });

  it('passes under a hero in a jump', () => {
    const { game, boat } = aboard();
    Object.assign(game.player, { airborne: true, state: 'air', y: boat.y - DECK_DEVIL.height - 2 });
    devilAt(game, boat, { x: boat.x + 90 });
    run(game, 90);

    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('is hopped by a raider on his feet, throws a stunned one, and spares those on a cart', () => {
    const { game, boat } = aboard(0);
    const spawn = (dx, over) =>
      Object.assign(spawnRaiderAt(game, 'knife', { x: boat.x + dx, y: boat.y }), over);
    const awake = spawn(60, { state: 'idle' });
    const stunned = spawn(90, { state: 'hurt', stateTime: 40 });
    const onCart = spawn(100, { state: 'idle', aboard: {} });
    devilAt(game, boat, { x: boat.x + 130 });
    let hopped = false;
    run(game, 60, () => {
      hopped ||= awake.airborne;
    });

    expect(hopped).toBe(true);
    expect(stunned.hp).toBeLessThan(stunned.maxHp);
    expect(onCart.hp).toBe(onCart.maxHp);
  });
});
