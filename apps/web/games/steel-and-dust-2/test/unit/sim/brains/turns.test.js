import { afterEach, describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../../src/data/missions/specs/25-neak-pean-crew.js';
import {
  countBlow,
  mayStrike,
  countToThrow,
  thinkTurn,
} from '../../../../src/sim/brains/enemy/turns.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { besideHero, standing } from '../../../support/river-crew.js';
import { createPlayingGame } from '../../../support/test-game.js';

const originalRandom = Math.random;
const { near, holds, throwsFirst, throwsEvery } = RIVER_CREW.turns;
const HERO = 640;

afterEach(() => {
  Math.random = originalRandom;
});

// a crew on the causeway, each at so many px from the hero
function crew(...places) {
  Math.random = () => 0;
  const scene = standing('causeway', HERO);
  const { game } = scene;
  const raiders = besideHero(scene, HERO, places);
  raiders.forEach(({ ai }) => Object.assign(ai, { cooldown: 0 }));
  const think = (raider) =>
    thinkTurn(game, raider, { distance: Math.abs(raider.x - game.player.x), playerDown: false });

  return { game, raiders, think };
}

describe('a turn to strike on this road', () => {
  it('goes to one near the hero, and not to one he is out of reach of', () => {
    const { raiders, think } = crew(['oarsman', near - 20], ['poler', -near - 20]);
    raiders.forEach(think);

    expect(raiders.map(({ hasToken }) => Boolean(hasToken))).toEqual([true, false]);
  });

  it('goes to one on each side of him at a time', () => {
    const { raiders, think } = crew(['oarsman', 60], ['diver', 88], ['poler', -60]);
    raiders.forEach(think);
    raiders.forEach(think);

    expect(raiders.map(({ hasToken }) => Boolean(hasToken))).toEqual([true, false, true]);
  });

  it('is given back when nothing comes of it, and the others are asked first', () => {
    const { raiders, think } = crew(['oarsman', 60]);
    const [oarsman] = raiders;
    think(oarsman);
    for (let tick = 0; tick <= holds; tick++) {
      think(oarsman);
    }

    expect(oarsman.hasToken).toBe(false);
    expect(oarsman.ai.cooldown).toBeGreaterThan(0);
  });

  it('is given back sooner once the hero has got away', () => {
    const { game, raiders, think } = crew(['oarsman', 60]);
    const [oarsman] = raiders;
    think(oarsman);
    game.player.x -= 200;
    for (let tick = 0; tick < holds / 3; tick++) {
      think(oarsman);
    }

    expect(oarsman.hasToken).toBe(false);
  });

  it('lets a third one wait while two strike', () => {
    const { game, raiders } = crew(['oarsman', 30], ['diver', -30], ['poler', 40]);
    const [oarsman, diver, poler] = raiders;
    oarsman.state = 'attack';
    expect(mayStrike(game, poler)).toBe(true);
    diver.state = 'attack';
    expect(mayStrike(game, poler)).toBe(false);
  });

  it('is no concern of one who throws: he has a clock of his own', () => {
    const { game, raiders, think } = crew(['bomber', 80]);
    const [bomber] = raiders;
    think(bomber);
    expect(bomber.hasToken).toBeFalsy();

    const ticksToThrow = () => {
      let ticks = 1;
      while (!countToThrow(game, bomber)) {
        ticks++;
      }

      countBlow(game, bomber);

      return ticks;
    };
    expect([ticksToThrow(), ticksToThrow()]).toEqual([throwsFirst, throwsEvery]);
  });
});

describe('a turn to strike on any other road', () => {
  it('is taken now and then by whoever has rested, wherever he stands', () => {
    const game = createPlayingGame();
    const raider = spawnRaiderAt(game, 'poler', { x: game.player.x + 300, y: game.player.y });
    raider.ai.cooldown = 0;
    Math.random = () => 0.02;
    thinkTurn(game, raider, { distance: 300, playerDown: false });

    expect(raider.hasToken).toBe(true);
    expect(countToThrow(game, raider)).toBe(true);
  });
});
