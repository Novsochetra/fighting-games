import { beforeAll, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { openZone, walk, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { tick } from '../../../src/sim/tick.js';

const REACH = 26;
const STRIKES_EVERY = 9;
const SECOND = 60;
// where the bull wades in, by the middle of the deck
const LAST_POOL = 696;
// nine whole rides: on a busy machine they outlast the ten seconds a hook has
const RIDES_TAKE = 60_000;
// what falls from a raider is thrown by the mission's number, and the dust it raises shifts the fight's dice: with a
// throw of their own the rides stay the same when a mission is put in before this one
const LOOT_SEED = 544923371;
const originalRandom = Math.random;
// at the end of a deck he stops, and jumps
let stoodAt = null;

const raidersOf = (game) =>
  game.fighters.filter(({ side, state }) => side === 'enemy' && state !== 'ko');

function aboardTheBull() {
  const index = zoneOf('baray');
  const { game, zone } = openZone(index);
  game.lootSeed = LOOT_SEED;
  const boat = game.boats.find((one) => one.convoy === index);
  Object.assign(game.player, { x: boat.x - 14, y: boat.y, facing: 1, airborne: false });
  Object.assign(game.player, { state: 'idle', entering: false });
  game.camera.x = zone.left;
  walk(game, boat.x + 40);

  return { game, zone, boat };
}

// a plain player: he goes at whoever is nearest and strikes, over the gap between two decks too, and keeps to
// the deck's middle when alone
function fight(game, boat, i, hero = game.player) {
  const near = raidersOf(game)
    .filter(({ aboard }) => !aboard)
    .sort((one, other) => Math.abs(one.x - hero.x) - Math.abs(other.x - hero.x))[0];
  const gap = (near ? near.x : boat.x + boat.width / 2) - hero.x;
  const isClose = Math.abs(gap) < (near ? REACH : 10);

  Object.assign(game.input.held, { right: !isClose && gap > 0, left: !isClose && gap < 0 });
  if (near && isClose) {
    hero.facing = Math.sign(gap) || hero.facing;
    game.input.pressed.light = i % STRIKES_EVERY === 0;
  }

  const { x } = hero;
  game.input.pressed.jump = !isClose && x === stoodAt;
  stoodAt = x;
  hero.hp = hero.maxHp;
  tick(game);
}

const isSeen = ({ camera }, { x }) => x > camera.x && x < camera.x + VIEW_WIDTH;

// every stretch, in ticks, with no raider on the screen, by the place in the zone where it ends
function lulls(seed, limit = 4200) {
  Math.random = seededRandom(seed);
  const { game, zone, boat } = aboardTheBull();
  const found = [];
  let alone = 0;
  for (let i = 0; i < limit && !boat.hasLanded; i++) {
    fight(game, boat, i);
    if (raidersOf(game).some((raider) => isSeen(game, raider))) {
      found.push({ ticks: alone, endsAt: boat.x + boat.width / 2 - zone.left });
      alone = 0;
    } else {
      alone++;
    }
  }

  expect(boat.hasLanded).toBe(true);

  return found;
}

const longest = (stretches) => Math.max(...stretches.map(({ ticks }) => ticks));

describe('the fights on the elephant', () => {
  let rides;

  beforeAll(() => {
    rides = Array.from({ length: 9 }, (_, seed) => lulls(seed + 1));
    Math.random = originalRandom;
  }, RIDES_TAKE);

  it('leave a hero who goes at every raider no five seconds without one before the last pool', () => {
    const before = rides.map((ride) => longest(ride.filter(({ endsAt }) => endsAt < LAST_POOL)));

    expect(Math.max(...before)).toBeLessThan(5 * SECOND);
  });

  // but for one ride: he may leap after a raider, miss his cart and lie on the bed meanwhile
  it('leave him the last pool to himself for a breath, on every ride but one', () => {
    const breaths = rides
      .map((ride) => longest(ride.filter(({ endsAt }) => endsAt > LAST_POOL)))
      .sort((one, other) => one - other);

    expect(breaths[1]).toBeGreaterThan(2.5 * SECOND);
    expect(breaths.at(-1)).toBeLessThan(7 * SECOND);
  });

  // where the bull is as the last men come over from the carts, and how long the fight goes on once it has moored
  function lastFight(seed) {
    Math.random = seededRandom(seed);
    const { game, boat, zone } = aboardTheBull();
    const { stage } = game;
    const index = stage.zoneIndex;
    const last = zone.waves.findLastIndex(({ kinds }) => kinds.length);
    const seen = { comeAt: null, moored: 0 };
    for (let i = 0; i < 4500 && stage.zoneIndex === index; i++) {
      fight(game, boat, i);
      seen.moored += boat.hasLanded ? 1 : 0;
      if (stage.waveIndex >= last) {
        seen.comeAt ??= boat.x + boat.width / 2 - zone.left;
      }
    }

    return seen;
  }

  const middle = (values) => values.sort((one, other) => one - other)[values.length >> 1];

  // the middle ride: this simple player may jump to and fro over a raider for ever
  it('go on as he lands, rather than wait for the bull to stand still', () => {
    const fights = [1, 2, 3, 4, 5, 6, 7].map(lastFight);
    Math.random = originalRandom;

    expect(middle(fights.map(({ comeAt }) => comeAt))).toBeLessThan(1260);
    expect(middle(fights.map(({ moored }) => moored))).toBeLessThan(21 * SECOND);
  }, 60_000);
});
