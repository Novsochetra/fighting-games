import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { DRY_BED } from '../../../src/data/boats.js';
import { ULTIMATES } from '../../../src/data/ultimates/index.js';
import { currentZone } from '../../../src/sim/stage/mission.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import {
  BED,
  COURT,
  DECK,
  MOAT,
  RIDE,
  WALL,
  cartsOf,
  convoyBoat,
  keepAlive,
  raidersOf,
  rideGame,
  useRide,
} from '../../support/baray-ride.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks, tap } from '../../support/test-game.js';

useRide();

const originalRandom = Math.random;
const BANK = 184 - DECK;
const middleOf = (boat) => boat.x + boat.width / 2;

// a hero who walks aboard and keeps to the middle of the deck
function holdMiddle(game, hero, boat) {
  const gap = middleOf(boat) - hero.x;
  const input = hero.input ?? game.input;
  input.held.right = gap > 8;
  input.held.left = gap < -8;
}

// every raider a little while on his feet on the deck is beaten
function beatRaiders(game, tick) {
  if (tick % 90 === 0) {
    raidersOf(game)
      .filter((raider) => !raider.aboard)
      .forEach((raider) => knockOut(game, raider, 1));
  }
}

function ride(game, boat, { ticks, each = () => {} }) {
  keepAlive(game, ticks, (_, tick) => {
    [game.player, game.partner].filter(Boolean).forEach((hero) => holdMiddle(game, hero, boat));
    beatRaiders(game, tick);
    each(tick);
  });
}

describe('the ride over the dry bed', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('takes one hero from bank to bank, every raider coming up by cart, and calls at both ends', () => {
    const { game, boat, sounds } = rideGame(BED);
    const seen = { waves: new Set(), carts: new Set(), least: Infinity };
    ride(game, boat, {
      ticks: 2300,

      each: () => {
        seen.waves.add(game.stage.waveIndex);
        cartsOf(game).forEach((cart) => seen.carts.add(cart));
        seen.least = Math.min(seen.least, game.player.x - boat.x);
      },
    });

    expect(boat.x).toBe(boat.mooring);
    expect([...seen.waves]).toEqual(expect.arrayContaining([0, 1, 2]));
    expect(seen.carts.size).toBeGreaterThanOrEqual(5);
    expect(sounds.filter((key) => key === 'trumpet')).toHaveLength(2);
    expect(sounds).toContain('bell');
    // the one splash is the elephant's own, in the pool
    expect(sounds.filter((key) => key === 'splash')).toHaveLength(1);
    expect(game.player.y).toBe(BANK);

    press(game, 'right');
    keepAlive(game, 90);
    expect(game.player.y).toBe(BANK);
    expect(game.player.x).toBeGreaterThan(boat.x + boat.width);
  });

  it('keeps the zone until the elephant has landed, so the wind of the wall never blows on it', () => {
    const { game, boat } = rideGame(BED);
    const early = [];
    ride(game, boat, {
      ticks: 2300,

      each: () => {
        if (game.stage.zoneIndex === WALL && boat.x < boat.mooring) {
          early.push(boat.x);
        }
      },
    });

    expect(early).toEqual([]);
    expect(game.stage.zoneIndex).toBe(WALL);
  });

  it('waits for both heroes, and neither is dragged off the deck on the way', () => {
    const { game, boat } = rideGame(BED, { coop: true });
    const { player, partner } = game;
    const falls = [];
    press(game, 'right');
    keepAlive(game, 60, () => {
      if (player.x > boat.x + 40) {
        release(game, 'right');
      }

      partner.x = boat.x - 60;
    });
    expect(player.x).toBeGreaterThan(boat.x);
    expect(boat.sailing).toBe(false);

    game.lakeRaid.raised = currentZone(game).dustDevils.map(({ at }) => at);
    ride(game, boat, {
      ticks: 2300,

      each: () => {
        // nobody to throw them off: only the way itself is tried here
        game.stage.spawnQueue = [];
        game.fighters = [player, partner];
        falls.push(...[player, partner].filter((hero) => hero.y > BANK + 30).map(({ x }) => x));
      },
    });
    expect(boat.x).toBe(boat.mooring);
    expect(falls).toEqual([]);
  });

  it('leaves the raft where it lies while the elephant walks', () => {
    const { game, boat } = rideGame(BED);
    const raft = convoyBoat(game, MOAT);
    const { x } = raft;
    ride(game, boat, { ticks: 600 });

    expect(boat.sailing).toBe(true);
    expect([raft.sailing, raft.x]).toEqual([false, x]);
  });

  it('bursts a body over the side in dust, and sets a hero back on the deck', () => {
    const { game, boat, sounds } = rideGame(BED);
    ride(game, boat, { ticks: 90 });
    const { player } = game;
    const hp = player.maxHp;
    Object.assign(player, { x: boat.x + 130, y: BANK - 20, airborne: true, state: 'air', hp });
    game.fighters = [player];
    let lowest = 0;
    keepAlive(game, 60, () => {
      lowest = Math.max(lowest, player.y);
    });

    expect(lowest).toBeLessThanOrEqual(DRY_BED.level);
    expect(player.y).toBe(BANK);
    expect(player.x).toBeGreaterThan(boat.x);
    expect(sounds).toContain('dustBurst');
    expect(sounds).not.toContain('splash');
  });
});

describe('a deck nobody is lost from', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('waits again for a hero who gets off it onto the bank it has just left', () => {
    const { game, boat } = rideGame(BED);
    ride(game, boat, { ticks: 40 });
    expect(boat.sailing).toBe(true);

    Object.assign(game.player, { x: boat.x - 40, y: BANK, airborne: false, state: 'idle' });
    release(game, 'left');
    release(game, 'right');
    const { x } = boat;
    keepAlive(game, 200);
    expect([boat.x - x, boat.sailing]).toEqual([0, false]);

    Object.assign(game.player, { x: boat.x + 20 });
    keepAlive(game, 60);
    expect(boat.x).toBeGreaterThan(x + 20);
  });

  it('stands still on the screen while it walks, and the hero on it', () => {
    const { game, boat } = rideGame(BED);
    ride(game, boat, { ticks: 120 });
    release(game, 'left');
    release(game, 'right');
    keepAlive(game, 40);
    const seen = new Set();
    keepAlive(game, 100, () => {
      const camera = Math.round(game.camera.x);
      seen.add([boat.x - camera, game.player.x - camera].join());
    });

    expect(seen.size).toBe(1);
  });

  it.each(Object.keys(ULTIMATES))(
    'has %s back on it after the ultimate, unhurt, and stands still for it',
    (hero) => {
      const { game, boat } = rideGame(BED);
      game.settings.hero = hero;
      ride(game, boat, { ticks: 120 });
      release(game, 'left');
      release(game, 'right');
      const { player } = game;
      const { x } = boat;
      let lowest = 0;
      game.ultMeter = 100;
      tap(game, 'ult');
      expect(player.state).toBe('ult');
      for (let i = 0; i < 500 && player.state === 'ult'; i++) {
        lowest = Math.max(lowest, player.y);
        runTicks(game, 1);
      }

      runTicks(game, 30);
      expect(lowest).toBeLessThanOrEqual(BANK);
      expect([player.y, player.hp]).toEqual([BANK, player.maxHp]);
      expect(player.x).toBeGreaterThanOrEqual(boat.x);
      expect(player.x).toBeLessThanOrEqual(boat.x + boat.width);
      expect(boat.x - x).toBeLessThan(25);
    },
  );
});

describe('the quiet crossing', () => {
  it('carries the heroes over with nobody to fight, under its own name, and on to the boss', () => {
    const { game, boat, sounds } = rideGame(MOAT);
    const banners = [];
    ride(game, boat, {
      ticks: 700,
      each: () => banners.push([game.banner?.text, boat.x < boat.mooring]),
    });

    expect(boat.x).toBe(boat.mooring);
    expect(banners.some(([text]) => text === 'The Moat')).toBe(true);
    expect(banners.some(([text, crossing]) => text === 'Go!' && crossing)).toBe(false);
    expect(raidersOf(game)).toEqual([]);
    expect(sounds.filter((key) => key === 'trumpet')).toEqual([]);
    expect(game.stage.zoneIndex).toBe(COURT);

    press(game, 'right');
    keepAlive(game, 500);
    expect(game.boss?.kind).toBe(RIDE.boss);
  });
});
