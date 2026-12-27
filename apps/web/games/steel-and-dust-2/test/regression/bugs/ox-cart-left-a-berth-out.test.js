import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { BED, cartsOf, keepAlive, rideGame, useRide } from '../../support/baray-ride.js';
import { seededRandom } from '../../support/seeded-random.js';

useRide();

const { apart } = BOAT_KINDS.oxCart;
const originalRandom = Math.random;

// the elephant well out on the bed, or in at his landing, with these men behind him in their carts
function chase(kinds, { moored = false } = {}) {
  const { game, boat } = rideGame(BED);
  boat.x = moored ? boat.mooring : boat.x + 300;
  Object.assign(boat, { sailing: true, moving: !moored });
  Object.assign(game.player, { x: boat.x + 90, y: boat.y });
  game.arena = { left: boat.x - 700, right: boat.mooring + 192 };
  game.camera.x = game.player.x - 161;
  Object.assign(game.stage, { waveIndex: 3 });
  kinds.forEach((kind) => launchRaiderBoat(game, { kind, side: -1 }));

  return { game, boat, carts: cartsOf(game) };
}

// a cart that came while the one before it still lay at the deck stayed its whole length behind when that one
// had gone: its men stood over the open bed with no way across, and the fight never ended
describe('the second ox-cart behind the deck', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('sends its men over the stage of the first, which stays for them', () => {
    const { game, boat, carts } = chase(['knife', 'knife', 'knife', 'hauler']);
    const [first, second] = carts;
    keepAlive(game, 200);
    expect(second.berth).toBe(1);

    const [hauler] = second.raiders;
    game.fighters = game.fighters.filter((one) => !first.raiders.includes(one));
    // as long as he hooks from there
    keepAlive(game, 400, () => {
      Object.assign(game.player, { x: boat.x + 90, y: boat.y, vx: 0 });
      Object.assign(hauler.ai, { stayed: 0, hooks: 0 });
    });
    expect(first.state).toBe('docked');
    expect(boat.x - hauler.x).toBeLessThan(apart.behind + 14);
  });

  it('comes up into the place the first has left', () => {
    const { game, boat, carts } = chase(['knife', 'knife', 'knife', 'hauler']);
    const [first, second] = carts;
    keepAlive(game, 1);
    first.gone = true;
    game.fighters = game.fighters.filter((one) => !first.raiders.includes(one));
    keepAlive(game, 200, () => {
      Object.assign(game.player, { x: boat.x + 90, y: boat.y, vx: 0 });
    });

    expect(boat.x - second.x - second.width).toBeCloseTo(apart.behind);
  });

  it('sends its hauler ashore once the deck lies at the landing', () => {
    const { game, boat } = chase(['hauler'], { moored: true });
    const hauler = game.fighters.find(({ kind }) => kind === 'hauler');
    const ashore = boat.x + boat.width + 60;

    keepAlive(game, 900, () => {
      Object.assign(game.player, { x: ashore, y: boat.y, vx: 0, vy: 0, airborne: false });
      // it is the landing that sends him, not that he has stayed long enough
      Object.assign(hauler.ai, { stayed: 0, hooks: 0 });
    });
    // he keeps that far from a hero to throw his hook; on his cart he would be further off
    expect(Math.abs(hauler.x - ashore)).toBeLessThanOrEqual(ENEMY_TYPES.hauler.spacing[1]);
  });
});
