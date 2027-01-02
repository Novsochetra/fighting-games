import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { playBySigns } from '../../support/prism-hunter-bot.js';
import {
  BEAM,
  clearTheCrown,
  column,
  comeToTheCrown,
  GROUND_OF_HIS,
  onCrown,
  SLEEPS_AT,
  wakeOnTheCrown,
  walkOn,
} from '../../support/prism-hunter-crown.js';
import { playMove, runUntil } from '../../support/prism-hunter-duel.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONGEST_FIGHT = 60 * 240;
const FASTEST_SLIDE = 2;
const MOVES = [
  ...['hunterThrust', 'hunterLowBeam', 'hunterTwoBeams', 'hunterShot'],
  ...['hunterLeap', 'hunterDarts', 'hunterCage'],
];

// he begins on the beam, and goes wherever the signs send him from there
const fromTheBeam = (game) => (tick) => {
  if (tick === 0) {
    Object.assign(game.player, { x: onCrown(BEAM.x), y: BEAM.row, airborne: false, vy: 0 });
  }

  playBySigns(game, tick);
};

const onTheBeam = (game) => () => {
  if (game.player.state === 'idle') {
    Object.assign(game.player, { x: onCrown(BEAM.x), y: BEAM.row, airborne: false, vy: 0 });
  }
};

describe('the Prism Hunter on his own crown', () => {
  beforeEach(() => {
    Math.random = seededRandom(21);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('sleeps out of sight till the last raiders are down, and the screen goes on to him', () => {
    const game = comeToTheCrown();
    expect(game.boss).toBe(null);
    clearTheCrown(game);
    expect(game.boss.x).toBeGreaterThan(game.arena.right + game.boss.def.halfWidth);

    walkOn(game);
    const lefts = [game.arena.left];
    runUntil(game, () => {
      lefts.push(game.arena.left);
      expect(game.boss).toMatchObject({ x: onCrown(SLEEPS_AT), move: { whose: 'prismHunter' } });

      return !game.arena.slidesTo;
    });
    expect(Math.max(...lefts.slice(1).map((left, i) => left - lefts[i]))).toBe(FASTEST_SLIDE);
    expect(game.arena).toEqual({
      left: onCrown(GROUND_OF_HIS.left),
      right: onCrown(GROUND_OF_HIS.right),
    });
  });

  it.each(MOVES)('%s lets go by who heeds its sign, up on the low beam too', (move) => {
    const game = wakeOnTheCrown();
    const places = { hero: column(BEAM.x), hunter: column(820) };
    expect(playMove(game, move, { ...places, steer: fromTheBeam(game) })).toBe(0);
  });

  it.each(MOVES)('%s strikes who stays on the low beam', (move) => {
    const game = wakeOnTheCrown();
    const places = { hero: column(BEAM.x), hunter: column(800) };
    expect(playMove(game, move, { ...places, steer: onTheBeam(game) })).toBeGreaterThan(0);
  });

  it.each([[null], ['ember']])('is beaten by who goes by the signs (partner: %s)', (partner) => {
    const game = wakeOnTheCrown({ partner });
    const heroes = heroesOf(game);
    for (let tick = 0; game.boss.state !== 'ko' && tick < LONGEST_FIGHT; tick++) {
      heroes.forEach((hero) => playBySigns(game, tick, hero));
      runTicks(game, 1);
    }

    expect(game.boss.state).toBe('ko');
    heroes.forEach((hero) => expect(hero.hp).toBeGreaterThan(0));
  });
});
