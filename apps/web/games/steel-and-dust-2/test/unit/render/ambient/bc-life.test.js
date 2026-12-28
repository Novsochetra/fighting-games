import { describe, expect, it } from 'vitest';
import { fallAt } from '../../../../src/render/scene/ambient/bc-fall.js';
import { fireflyAt, glowOf } from '../../../../src/render/scene/ambient/bc-fireflies.js';
import { flightAt } from '../../../../src/render/scene/ambient/bc-flight.js';
import { flutterAt, lastingShare } from '../../../../src/render/scene/ambient/bc-flutter.js';
import { flightOf, walkAt } from '../../../../src/render/scene/ambient/bc-perch.js';
import { takeFright } from '../../../../src/render/scene/ambient/bc-startle.js';

const hero = (x, y = 150) => ({ x, y, hp: 1 });

describe("a bird's long line across the sky", () => {
  const bird = { from: [400, 60], to: [0, 80], speed: 2, every: 500 };

  it('starts at one end, heads for the other and is turned that way', () => {
    expect(flightAt(bird, 0)).toMatchObject({ x: 400, foot: 60, flip: true });
    expect(flightAt(bird, 100).x).toBeLessThan(400);
  });

  it('is away till it is due again, and then flies the same line', () => {
    expect(flightAt(bird, 450)).toBeNull();
    expect(flightAt(bird, 500)).toEqual(flightAt(bird, 0));
  });
});

describe('one that is put to flight', () => {
  const perch = { flees: { near: 60 } };
  const spot = { x: 100, row: 152 };

  it('stays while nobody is near', () => {
    expect(takeFright({ ...perch }, spot, { game: { player: hero(300) }, tick: 5 })).toBeNull();
  });

  it('flees away from the hero, and keeps count of how long ago', () => {
    const one = { ...perch };
    const game = { player: hero(70) };

    expect(takeFright(one, spot, { game, tick: 10 })).toEqual({ since: 0, away: 1 });
    game.player.x = 900;
    expect(takeFright(one, spot, { game, tick: 40 })).toEqual({ since: 30, away: 1 });
  });

  it('is back on its spot when a new run brings new heroes', () => {
    const one = { ...perch };
    takeFright(one, spot, { game: { player: hero(70) }, tick: 10 });

    expect(takeFright(one, spot, { game: { player: hero(500) }, tick: 400 })).toBeNull();
  });

  it('gathers pace as it goes up, and a hopper comes down again', () => {
    const early = flightOf({ vx: 2, vy: 1 }, 6, 150);
    const later = flightOf({ vx: 2, vy: 1 }, 40, 150);
    const hop = flightOf({ vx: 1, vy: 2.4, gravity: 0.16 }, 50, 150);

    expect(later.foot).toBeLessThan(early.foot);
    expect(later.across).toBeGreaterThan(early.across * 4);
    expect(hop.foot).toBeGreaterThan(150);
  });
});

describe('one that stalks', () => {
  const perch = {
    x: 10,
    frames: ['stand'],
    stalks: { from: 10, to: 30, speed: 1, rest: 50, frames: ['step'] },
  };

  it('walks while it moves and stands while it rests', () => {
    expect(walkAt(perch, 5)).toMatchObject({ x: 15, name: 'step', flip: false });
    expect(walkAt(perch, 40)).toMatchObject({ x: 30, name: 'stand' });
    expect(walkAt(perch, 75)).toMatchObject({ name: 'step', flip: true });
  });
});

describe('a butterfly', () => {
  const thing = { x: 100, y: 120, reach: [20, 10], leg: 40, rests: 4 };

  it('stays within its reach of home and never jumps', () => {
    let last = flutterAt(thing, 0);
    for (let tick = 1; tick < 640; tick++) {
      const at = flutterAt(thing, tick);
      expect(Math.abs(at.x - 100)).toBeLessThanOrEqual(20);
      expect(Math.hypot(at.x - last.x, at.y - last.y)).toBeLessThan(4);
      last = at;
    }
  });

  it('sits on its home now and then', () => {
    expect(flutterAt(thing, 30)).toMatchObject({ x: 100, y: 120, rests: true });
  });

  it('is gone once the light has', () => {
    const fading = { gone: [200, 400] };

    expect(lastingShare(fading, 100)).toBe(1);
    expect(lastingShare(fading, 300)).toBe(0.5);
    expect(lastingShare(fading, 500)).toBe(0);
  });
});

describe('fireflies', () => {
  it('those in step blink together, the others each in its own time', () => {
    const together = [1, 2, 3, 4].map((seed) => glowOf(seed, 17, true));
    const alone = [1, 2, 3, 4, 5, 6].map((seed) => glowOf(seed, 17, false));

    expect(new Set(together).size).toBe(1);
    expect(new Set(alone).size).toBeGreaterThan(1);
  });

  it('drift slowly about their swarm', () => {
    const swarm = { x: 200, y: 100, rx: 80, ry: 40 };
    const [before, after] = [fireflyAt(swarm, 7, 100), fireflyAt(swarm, 7, 101)];

    expect(Math.hypot(after.x - before.x, after.y - before.y)).toBeLessThan(2);
    expect(Math.abs(before.x - 200)).toBeLessThan(90);
  });
});

describe('a falling leaf', () => {
  const fall = { x: 100, y: 40, floor: 100, every: 400, speed: 0.5, lies: 60 };

  it('falls, lies where it lands, and is gone till the next', () => {
    expect(fallAt(fall, 10)).toMatchObject({ y: 45, landed: false });
    expect(fallAt(fall, 140)).toMatchObject({ y: 100, landed: true });
    expect(fallAt(fall, 200)).toBeNull();
    expect(fallAt(fall, 410).y).toBe(45);
  });
});
