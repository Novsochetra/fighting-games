import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { waterAt } from '../../../src/sim/stage/terrain.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const RIDE = 220;

// only the heroes and the elephant: a cart would catch him
function clear(game) {
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  game.boats = game.boats.filter(({ kind }) => kind !== 'oxCart');
  game.stage.spawnQueue = [];
}

const standOn = (boat, hero, x) =>
  Object.assign(hero, {
    ...{ x: boat.x + x, y: boat.y, facing: 1, state: 'idle' },
    ...{ airborne: false, entering: false, away: false },
  });

// the elephant is well out on the bed, `far` further than it walks in RIDE ticks, and whoever `falls` comes down
// `past` its deck
function fallOff({ past = 30, far = 0, partner, falls = 'player' } = {}) {
  const { game } = openZone(zoneOf('baray'), { partner });
  const boat = game.boats.find(({ kind }) => kind === 'elephant');
  boat.x += far;
  game.fighters.forEach((hero, i) => standOn(boat, hero, 40 + 20 * i));
  for (let i = 0; i < RIDE; i++) {
    runTicks(game, 1);
    clear(game);
  }

  const hero = game[falls];
  const x = past > 0 ? boat.x + boat.width + past : boat.x + past;
  Object.assign(hero, { x, y: boat.y - 10, vy: 1, vx: 0, airborne: true, state: 'air' });

  return { game, boat, hero, water: waterAt(game.terrain, x) };
}

function live({ game, hero }, ticks, each = () => {}) {
  const seen = [];
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    clear(game);
    seen.push({ x: hero.x, y: hero.y, state: hero.state, hp: hero.hp });
    each();
  }

  return seen;
}

describe('a hero who falls off the ride on the dry baray', () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('lies on the line of the bed for a third of a second, and is never gone from the picture', () => {
    const fall = fallOff();
    const seen = live(fall, 140);
    const lain = seen.filter(({ state, y }) => state === 'down' && y === fall.water.level);

    expect(lain.length).toBeGreaterThanOrEqual(20);
    expect(lain.length).toBeLessThanOrEqual(30);
    seen.slice(1).forEach(({ x, y }, i) => {
      expect(Math.abs(y - seen[i].y)).toBeLessThan(9);
      expect(Math.abs(x - seen[i].x)).toBeLessThan(6);
    });
  });

  it.each([30, -30])('leaps back over the edge of the deck he fell from (%i)', (past) => {
    const fall = fallOff({ past });
    const seen = live(fall, 110);
    const { boat, hero } = fall;

    expect(Math.min(...seen.slice(40).map(({ y }) => y))).toBeLessThan(boat.y - 8);
    expect(hero.y).toBe(boat.y);
    expect(hero.airborne).toBe(false);
    const inward = past > 0 ? boat.x + boat.width - hero.x : hero.x - boat.x;
    expect(inward).toBeGreaterThan(8);
    expect(inward).toBeLessThan(boat.width / 2);
  });

  it('loses the second and his combo, but no health, and nothing strikes him meanwhile', () => {
    const fall = fallOff();
    const { game, hero } = fall;
    Object.assign(game.combo, { count: 7, timer: 400 });
    const hp = hero.hp;
    const open = [];
    live(fall, 90, () => {
      if (hero.fallen) {
        open.push(hero.invincible);
      }
    });

    expect(hero.hp).toBe(hp);
    expect(game.combo.count).toBe(0);
    expect(open.length).toBeGreaterThan(40);
    expect(Math.min(...open)).toBeGreaterThan(0);
  });

  it('heeds no button till he is back on the deck', () => {
    const fall = fallOff();
    const { game, hero } = fall;
    live(fall, 90, () => {
      Object.assign(game.input.held, { left: Boolean(hero.fallen) });
      Object.assign(game.input.pressed, { jump: Boolean(hero.fallen) });
      if (hero.fallen) {
        expect(['down', 'getup', 'air']).toContain(hero.state);
      }
    });

    expect(hero.fallen).toBeFalsy();
  });

  it('comes down in a burst with an edge to it, and in a pool in a splash', () => {
    const bursts = (fall) => {
      const names = new Set();
      live(fall, 40, () => fall.game.summons.forEach(({ sprite }) => names.add(sprite)));

      return names;
    };

    const dry = bursts(fallOff());
    expect(dry).toContain('pkBedBurst');
    expect(dry).not.toContain('pkSplash');

    const wet = bursts(fallOff({ far: 460 }));
    expect(wet).toContain('pkSplash');
    expect(wet).not.toContain('pkBedBurst');
  });

  it('has a second hero lie there and leap back like the first', () => {
    const fall = fallOff({ partner: 'ember', falls: 'partner' });
    const seen = live(fall, 110);

    expect(seen.filter(({ state }) => state === 'down').length).toBeGreaterThanOrEqual(20);
    expect(fall.hero.y).toBe(fall.boat.y);
    expect(fall.game.player.y).toBe(fall.boat.y);
  });
});
