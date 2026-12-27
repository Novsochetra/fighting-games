import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { BED, cartsOf, keepAlive, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

const { apart } = BOAT_KINDS.oxCart;

// the elephant well out on the bed, and two carts behind him, the nearer one's men beaten
function chase() {
  const { game, boat } = rideGame(BED);
  boat.x += 300;
  Object.assign(boat, { sailing: true, moving: true });
  Object.assign(game.player, { x: boat.x + 90, y: boat.y });
  game.arena = { left: boat.x - 700, right: boat.mooring + 192 };
  game.camera.x = game.player.x - 161;
  Object.assign(game.stage, { waveIndex: 3 });
  ['knife', 'knife', 'knife', 'runner'].forEach((kind) =>
    launchRaiderBoat(game, { kind, side: -1 }),
  );

  const [first, second] = cartsOf(game);
  const ride = (ticks) =>
    keepAlive(game, ticks, () => {
      Object.assign(game.player, { x: boat.x + 90, y: boat.y, vx: 0 });
    });
  while (second.state !== 'docked') {
    ride(1);
  }

  game.fighters = game.fighters.filter((one) => !first.raiders.includes(one));
  const [man] = second.raiders;
  Object.assign(man, { x: second.x + second.width - 20, y: second.y, state: 'idle' });

  return { game, boat, first, man, ride };
}

// it drove off as the last man behind it had his feet off his own cart, and he came down on the bed where
// it had been: out of sight, two or three men of a wave were lost so
describe('an empty ox-cart', () => {
  it('stays for one who is in the air on his way over to it', () => {
    const { game, first, man, ride } = chase();
    for (let i = 0; i < 300 && !man.airborne; i++) {
      ride(1);
    }

    expect(man.airborne).toBe(true);
    // the hero has gone on, and both carts are out of his sight
    first.wait = 500;
    game.camera.x = first.x + 130;
    for (let i = 0; i < 90 && man.airborne; i++) {
      ride(1);
    }

    expect(man.airborne).toBe(false);
    expect(man.y).toBe(first.y);
    expect(game.fighters).toContain(man);
  });

  // struck back off the deck, or backing off, they stood on it far behind, with no way over and out of reach, and
  // the fight never ended
  it('comes up again with men who have come back onto it', () => {
    const { game, boat, first, man, ride } = chase();
    game.fighters = [game.player];
    Object.assign(first, { state: 'leaving', pace: 0 });
    ride(60);
    expect(boat.x - first.x - first.width).toBeGreaterThan(40);

    Object.assign(man, { x: first.x + 40, y: first.y, vx: 0, airborne: false, state: 'idle' });
    game.fighters.push(man);
    ride(80);
    expect(boat.x - first.x - first.width).toBeLessThan(apart.behind + 8);
    expect(man.x).toBeGreaterThan(boat.x);
    expect(man.y).toBe(boat.y);
  });
});
