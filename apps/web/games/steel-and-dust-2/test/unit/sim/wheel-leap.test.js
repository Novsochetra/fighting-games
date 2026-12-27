import { describe, expect, it } from 'vitest';
import { THOUSAND_CUTS } from '../../../src/data/ultimates/thousand-cuts.js';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  leapLift,
  reachOf,
  sideToStrike,
  startWheelLeap,
  wheelThrough,
} from '../../../src/sim/ultimates/wheel-leap.js';
import { createPlayingGame } from '../../support/test-game.js';

const { leapAt, landAt, leapHeight, leapReach, leapOpen } = THOUSAND_CUTS;
const player = { x: 100, facing: -1 };
const at = (...xs) => xs.map((x) => ({ x }));

describe('the side he leaps at', () => {
  it('is the one with more raiders, even with a nearer one behind him', () => {
    expect(sideToStrike(player, at(90, 150, 160))).toBe(1);
    expect(sideToStrike(player, at(110, 40, 50))).toBe(-1);
  });

  it('is the nearer one with as many on each, and the way he faces with nobody', () => {
    expect(sideToStrike(player, at(60, 120))).toBe(1);
    expect(sideToStrike(player, [])).toBe(-1);
  });
});

describe('how far he leaps', () => {
  const [least, most] = leapReach;

  it('is into the middle of the raiders ahead, whoever stands behind him', () => {
    expect(reachOf(player, at(50, 30, 105))).toBe(60);
  });

  it('is never less than a leap, nor more than he can', () => {
    expect(reachOf(player, at(95))).toBe(least);
    expect(reachOf(player, at(-300))).toBe(most);
  });

  it('is a leap of its own with nobody ahead', () => {
    expect(reachOf(player, at(150))).toBe(leapOpen);
    expect(reachOf(player, [])).toBe(leapOpen);
  });

  it.each([1, -1])('lands him inside the arena from its very edge, facing %i', (facing) => {
    const game = createPlayingGame({ settings: { hero: 'angkor' } });
    const hero = game.player;
    const { min, max } = arenaBounds(game, hero);
    const edge = facing === 1 ? max : min;
    Object.assign(hero, { x: edge - facing * 5, facing });
    startWheelLeap(game, hero);
    for (let time = leapAt; time <= landAt; time++) {
      wheelThrough(game, hero, time);
    }

    expect(hero.x).toBe(edge);
    expect(hero.y).toBe(groundAt(game.terrain, edge));
  });
});

describe('the arc of his leap', () => {
  it('hangs near the top and never goes over it', () => {
    const lifts = [];
    for (let time = leapAt; time <= landAt; time++) {
      lifts.push(leapLift(time));
    }

    expect(lifts[0]).toBe(0);
    expect(lifts.at(-1)).toBe(0);
    expect(Math.max(...lifts)).toBe(leapHeight);
    expect(lifts.filter((lift) => lift > leapHeight * 0.8).length).toBeGreaterThan(
      lifts.length / 2,
    );
  });
});
