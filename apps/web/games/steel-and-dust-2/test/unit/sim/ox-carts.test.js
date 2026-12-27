import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { strikeLakeProps } from '../../../src/sim/hazards/lake-strikes.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { updateRaiderBoat } from '../../../src/sim/hazards/raider-boats.js';
import { BED, cartsOf, rideGame, useRide } from '../../support/baray-ride.js';

useRide();

const { width, leads, apart } = BOAT_KINDS.oxCart;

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

describe('an ox-cart beside the elephant', () => {
  // it lay with its wheel behind the bull's head, or its ox under his belly
  it('trots up from behind and lies clear of the deck, never going backward', () => {
    const ride = chase(-1);
    const { boat, cart } = ride;
    const ways = [];
    let last = cart.x;
    run(ride, 300, () => {
      ways.push(cart.x - last);
      last = cart.x;
    });

    expect(cart.state).toBe('docked');
    expect(boat.x - cart.x - width).toBeCloseTo(apart.behind);
    expect(Math.min(...ways)).toBeGreaterThanOrEqual(0);
    expect(cart.y).toBe(boat.y - 6);
  });

  it('stands waiting ahead until the deck has come up to it, then goes along', () => {
    const ride = chase(1);
    const { game, boat, cart } = ride;
    const start = cart.x;
    run(ride, 100);
    expect([cart.x, cart.state, cart.moving]).toEqual([start, 'racing', false]);

    boat.x = start - boat.width - apart.ahead;
    run({ game, cart }, 1);
    expect(cart.state).toBe('docked');
    boat.x += 20;
    run(ride, 20);
    expect(cart.x).toBeCloseTo(start + 20);
  });

  it('ahead of the deck halts well short of the landing, and goes on behind once the deck is past it', () => {
    const ride = chase(1);
    const { boat, cart } = ride;
    boat.mooring = cart.x + 400;
    const halt = boat.mooring - 150;
    boat.x = cart.x - boat.width - apart.ahead;
    run(ride, 1);
    expect(cart.state).toBe('docked');

    for (let i = 0; i < 320; i++) {
      boat.x += 1;
      run(ride, 1);
      cart.raiders.forEach((raider) => Object.assign(raider, { x: cart.x + 40, y: cart.y }));
      expect(cart.x + width / 2).toBeLessThan(boat.mooring - 40);
    }

    boat.x = halt + width + apart.behind;
    run(ride, 2);
    expect(cart.side).toBe(-1);
    boat.x = boat.mooring;
    run(ride, 200);
    expect(boat.x - cart.x - width).toBeCloseTo(apart.behind);
  });

  it('waits ahead clear of the team of the next one, never standing in it', () => {
    const { game, boat } = chase(1, ['hauler', 'knife', 'knife', 'runner']);
    const [first, second] = cartsOf(game);

    expect(second.x).toBe(first.x + width + leads + apart.next);
    boat.x = first.x - boat.width - apart.ahead;
    [first, second].forEach((cart) => updateRaiderBoat(game, cart));
    expect([first.state, second.state]).toEqual(['docked', 'docked']);
  });

  it('is never behind one of its own kind, where the road has two', () => {
    const { game } = chase(-1, []);
    const boat = [['oxCart', 'oxCartSacks']];
    for (let i = 0; i < 7; i++) {
      launchRaiderBoat(game, { kind: 'knife', side: -1, boat });
    }

    expect(cartsOf(game).map(({ kind }) => kind)).toEqual(['oxCart', 'oxCartSacks', 'oxCart']);

    const last = game.boats.pop();
    launchRaiderBoat(game, { kind: 'knife', side: -1, boat });
    expect(cartsOf(game).at(-1).kind).toBe(last.kind);
  });

  it('lets a raider go who has leapt across before it was alongside, and nobody else', () => {
    const ride = chase(1, ['shield', 'knife']);
    const { boat, cart } = ride;
    const [leapt, waits] = cart.raiders;
    Object.assign(leapt, { x: boat.x + 90, y: boat.y, airborne: false });
    run(ride, 1);

    expect([cart.state, leapt.aboard, waits.aboard]).toEqual(['racing', null, cart]);
  });

  it('is struck by no blow, nor its ox', () => {
    const { game, cart } = chase(-1);
    const area = { x: cart.x - 20, y: cart.y - 40, width: 200, height: 160 };
    for (let i = 0; i < 6; i++) {
      strikeLakeProps(game, area, { direction: 1, struck: new Set() });
    }

    expect([cart.hits, cart.state]).toEqual([undefined, 'racing']);
  });

  it('brings three men, each in a place of his own until it lies alongside', () => {
    const ride = chase(-1, ['runner', 'knife', 'sling']);
    const { game, cart } = ride;
    expect(cartsOf(game)).toHaveLength(1);

    const crowd = () =>
      cart.raiders.forEach((raider) => Object.assign(raider, { x: cart.x + width - 4 }));
    crowd();
    run(ride, 1);
    const places = cart.raiders.map(({ x }) => cart.x + width - x);
    expect(places[0]).toBeGreaterThan(8);
    expect(places[1] - places[0]).toBeGreaterThan(18);
    expect(places[2] - places[1]).toBeGreaterThan(18);

    run(ride, 300);
    expect(cart.state).toBe('docked');
    crowd();
    run(ride, 1);
    expect(cart.raiders.every(({ x }) => x > cart.x + width - 14)).toBe(true);
  });

  it('keeps a hauler on its stage while the rest of its crew is free to go', () => {
    const ride = chase(-1, ['hauler', 'knife']);
    const { cart } = ride;
    run(ride, 300);
    const [hauler, runner] = cart.raiders;
    hauler.ai.stayed = 0;
    for (const raider of [hauler, runner]) {
      Object.assign(raider, { x: cart.x + width, y: cart.y, state: 'walk' });
    }

    run(ride, 1);
    expect(hauler.x).toBeLessThan(cart.x + width);
    expect(runner.x).toBe(cart.x + width);

    Object.assign(hauler, { x: cart.x + width, state: 'hurt' });
    run(ride, 1);
    expect(hauler.x).toBe(cart.x + width);
  });

  it.each(['hooks', 'ticks'])(
    'lets the hauler over too once he has stood there long enough: %s',
    (how) => {
      const ride = chase(-1, ['hauler']);
      const { cart } = ride;
      run(ride, 300);
      const [hauler] = cart.raiders;
      const { hooks, ticks } = ENEMY_TYPES.hauler.staysAboard;
      hauler.ai.stayed = 0;
      const stay = { hooks: hooks * 2, ticks };
      run(ride, stay[how], () => {
        const isHooking = how === 'hooks' && hauler.state !== 'attack';
        Object.assign(hauler, { x: cart.x + width - 8, state: isHooking ? 'attack' : 'idle' });
      });

      Object.assign(hauler, { x: cart.x + width, state: 'walk' });
      run(ride, 1);
      expect(hauler.x).toBe(cart.x + width);
    },
  );
});
