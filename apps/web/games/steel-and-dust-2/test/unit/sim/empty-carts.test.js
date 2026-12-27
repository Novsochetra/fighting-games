import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { updateRaiderBoat } from '../../../src/sim/hazards/raider-boats.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { fallAndBounce } from '../../../src/sim/items/loot-motion.js';
import { BED, cartsOf, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

const { width, leads, apart } = BOAT_KINDS.oxCart;
// the time an empty cart keeps its place, and a little over
const STAYS = 114;

// the elephant well out on the bed, a cart called up from one side of it
function chase(side, kinds = ['knife']) {
  const { game, boat, sounds } = rideGame(BED);
  Object.assign(boat, { x: boat.x + 400, sailing: true, moving: true });
  Object.assign(game.player, { x: boat.x + 52, y: boat.y });
  game.camera.x = game.player.x - 161;
  game.fighters = [game.player];
  kinds.forEach((kind) => launchRaiderBoat(game, { kind, side }));

  return { game, boat, sounds, cart: cartsOf(game)[0] };
}

function run({ game, cart }, ticks, each = () => {}) {
  for (let i = 0; i < ticks && !cart.gone; i++) {
    updateRaiderBoat(game, cart);
    each();
  }
}

function empty(game) {
  game.fighters = [game.player];
}

describe('an ox-cart nobody is left on', () => {
  it('left empty it slows, falls behind and tips over, and its place alongside is free', () => {
    const ride = chase(-1);
    const { game, boat, sounds, cart } = ride;
    run(ride, 300);
    empty(game);
    run(ride, STAYS);
    expect(cart.state).toBe('leaving');

    const { x } = cart;
    run(ride, 120, () => {
      boat.x += 0.6;
    });
    expect(cart.state).toBe('tipped');
    expect(cart.x - x).toBeLessThan(15);
    expect(game.terrain.platforms).not.toContain(cart);
    expect(sounds).toContain('timber');
    expect(sounds.filter((key) => key === 'oxCart')).toHaveLength(1);

    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    expect(cartsOf(game)[1].berth).toBe(0);
  });

  it('trots up again when one more comes as it has only begun to fall behind, to be its bridge', () => {
    const ride = chase(-1);
    const { game, boat, cart } = ride;
    run(ride, 300);
    empty(game);
    run(ride, STAYS);
    boat.x += 20;
    launchRaiderBoat(game, { kind: 'knife', side: -1 });
    const [, next] = cartsOf(game);
    run(ride, 60);

    expect([cart.state, cart.berth, next.berth]).toEqual(['docked', 0, 1]);
    expect(boat.x - cart.x - width).toBeCloseTo(apart.behind);
    expect(next.x + width + leads).toBeLessThan(cart.x);
  });

  it('goes over on its tail and then on its nose, no wreck near another', () => {
    const { game, boat } = chase(-1);
    const [first] = cartsOf(game);
    const second = { ...first, x: first.x + 90, state: 'leaving', pace: 0 };
    const third = { ...second, x: first.x + 130 };
    Object.assign(first, { state: 'leaving', pace: 0 });
    game.boats.push(second, third);
    game.terrain.platforms.push(second, third);
    game.fighters = [game.player];
    boat.x += 400;
    [first, second, third].forEach((cart) => updateRaiderBoat(game, cart));

    expect([first, second, third].map(({ state }) => state)).toEqual([
      'tipped',
      'leaving',
      'tipped',
    ]);
    expect([first.wreck, third.wreck]).toEqual(['oxCartWreck', 'oxCartWreckOver']);
  });

  it('keeps out of sight while a wreck lies in its way', () => {
    const ride = chase(-1);
    const { game, cart } = ride;
    const wreck = { ...cart, x: game.camera.x + 20, state: 'tipped', raiders: [] };
    game.boats.push(wreck);
    run(ride, 100);
    expect(cart.x + width + leads).toBeLessThan(game.camera.x);

    game.camera.x += 200;
    run(ride, 100);
    expect(cart.x + width + leads).toBeGreaterThan(game.camera.x - 100);
  });

  it('stands by the landing on its wheels: a wreck there would lie in sight of the moored deck for good', () => {
    const ride = chase(-1);
    const { game, boat, cart } = ride;
    boat.x = boat.mooring;
    Object.assign(cart, { x: boat.x - 240, state: 'leaving', pace: 0 });
    empty(game);
    run(ride, 60);
    expect(cart.state).toBe('leaving');

    cart.x -= 60;
    run(ride, 1);
    expect(cart.state).toBe('tipped');
  });

  it('ahead with nobody left on it runs off before the bull, and leaves no wreck in his way', () => {
    const ride = chase(1);
    const { game, boat, cart } = ride;
    boat.x = cart.x - boat.width - apart.ahead;
    boat.mooring = boat.x + 2000;
    run(ride, 1);
    empty(game);
    let nearest = Infinity;
    run(ride, 300, () => {
      nearest = Math.min(nearest, cart.x - boat.x - boat.width);
    });

    expect(nearest).toBeGreaterThanOrEqual(apart.ahead);
    expect(cart.gone).toBe(true);
    expect(game.terrain.platforms).not.toContain(cart);
  });

  it('near the bank ahead goes over, its ox set free to run back, not into the wall', () => {
    const ride = chase(1);
    const { game, boat, cart } = ride;
    Object.assign(cart, { x: boat.mooring - 60, state: 'docked' });
    boat.x = cart.x - boat.width - apart.ahead;
    empty(game);
    run(ride, 80);

    expect([cart.state, cart.fleesBack]).toEqual(['tipped', true]);
  });

  // Bug: before the last of the lake the ox galloped dry-shod over the open water.
  it.each([
    ['ahead over the dry bed', 600, false],
    ['back from a pool it would gallop into', 200, true],
  ])('goes over, its ox set free to run %s', (_way, away, fleesBack) => {
    const ride = chase(-1);
    const { game, boat, cart } = ride;
    boat.wallow = { from: boat.x + away, to: boat.x + away + 200, speed: 0.4 };
    run(ride, 300);
    empty(game);
    run(ride, STAYS + 120, () => {
      boat.x += 0.6;
    });

    expect([cart.state, cart.fleesBack]).toEqual(['tipped', fleesBack]);
  });

  it('jolts the loot on its stage across onto the deck as it is left behind', () => {
    const ride = chase(-1);
    const { game, boat, cart } = ride;
    run(ride, 300);
    empty(game);
    const lying = { kind: 'coin', y: cart.y, vx: 0, vy: 0, landed: true };
    game.loot = [4, 30, 58].map((dx) => ({ ...lying, x: cart.x + dx }));
    run(ride, STAYS);
    for (let i = 0; i < 120; i++) {
      game.loot.forEach((piece) => fallAndBounce(piece, game));
    }

    expect(game.loot.map(({ y }) => y)).toEqual([boat.y, boat.y, boat.y]);
    expect(game.loot.every(({ x }) => x > boat.x && x < boat.x + boat.width)).toBe(true);
  });

  it('lets nothing hang in the air over its wreck: what comes to lie on it later is jolted across or falls', () => {
    const ride = chase(-1);
    const { game, boat, cart } = ride;
    run(ride, 300);
    empty(game);
    run(ride, STAYS);
    const lying = { kind: 'coin', y: cart.y, vx: 0, vy: 0, landed: true };
    game.loot = [{ ...lying, x: cart.x + 60 }];
    run(ride, 1);
    game.loot.push({ ...lying, x: cart.x + 2 });
    boat.x += 50;
    for (let i = 0; i < 240; i++) {
      run(ride, 1);
      game.loot.forEach((piece) => fallAndBounce(piece, game));
    }

    expect(cart.state).toBe('tipped');
    const [near, far] = game.loot;
    expect(near.y).toBe(boat.y);
    expect(far.landed).toBe(true);
    expect(far.y).toBe(floorBelow(game.terrain, far.x, -Infinity));
  });
});
