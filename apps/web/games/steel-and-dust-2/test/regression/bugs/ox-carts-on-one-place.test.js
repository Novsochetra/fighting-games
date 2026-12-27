import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { BED, cartsOf, keepAlive, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

const { leads, width } = BOAT_KINDS.oxCart;

// the elephant well out on the bed, his rider at the tail so that both carts behind them are in sight
function chase() {
  const { game, boat } = rideGame(BED);
  boat.x += 300;
  Object.assign(boat, { sailing: true, moving: true });
  Object.assign(game.player, { x: boat.x + 30, y: boat.y });
  game.arena = { left: boat.x - 700, right: boat.mooring + 192 };
  game.camera.x = game.player.x - 161;
  Object.assign(game.stage, { waveIndex: 3 });
  ['knife', 'knife', 'knife', 'runner'].forEach((kind) =>
    launchRaiderBoat(game, { kind, side: -1 }),
  );

  const ride = (ticks) =>
    keepAlive(game, ticks, () => {
      Object.assign(game.player, { x: boat.x + 30, y: boat.y, vx: 0 });
    });

  return { game, boat, carts: cartsOf(game), ride };
}

function rideUntil(ride, isThere) {
  for (let i = 0; i < 900 && !isThere(); i++) {
    ride(1);
  }

  expect(isThere()).toBe(true);
}

// the second had closed up to the place of the first, which was leaving; called back, both kept that place,
// lay on top of each other, and the next one halted a whole cart short of them, its men out of sight behind a
// gap nobody could cross: the zone never opened
describe('two empty ox-carts called back at once', () => {
  it('take a place each, and the next one lies right behind them', () => {
    const { game, boat, carts, ride } = chase();
    const [first, second] = carts;
    rideUntil(ride, () => second.state === 'docked');
    game.fighters = [game.player];
    rideUntil(ride, () => carts.every(({ state }) => state === 'leaving'));

    launchRaiderBoat(game, { kind: 'hauler', side: -1 });
    const [, , third] = cartsOf(game);
    expect([first.berth, second.berth, third.berth]).toEqual([0, 1, 2]);

    rideUntil(ride, () => third.state === 'docked');
    expect(boat.x - first.x).toBeGreaterThan(width);
    expect(first.x - second.x).toBeGreaterThanOrEqual(width + leads);
    expect(second.x - third.x).toBeGreaterThanOrEqual(width + leads);
  });
});
