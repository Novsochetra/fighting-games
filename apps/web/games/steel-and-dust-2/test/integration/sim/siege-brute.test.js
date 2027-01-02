import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  BOMB_AT,
  BOMBS,
  CHARGE,
  CRUSH,
  GUN,
  HAMMER,
} from '../../../src/data/enemies/siege-brute-beats.js';
import { SIEGE_BRUTE_MOVES } from '../../../src/data/enemies/moves/siege-brute-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import {
  arena,
  court,
  duelWithSiegeBrute,
  heal,
  meetSiegeBrute,
  playMove,
} from '../../support/siege-brute-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const lengthOf = (move) => moveLength(SIEGE_BRUTE_MOVES[move]);
const STAIRS = 88;

const hold = (game, action, spans) => (tick) => {
  spans.forEach(([from, to]) => {
    if (tick === from) {
      press(game, action);
    }

    if (tick === to) {
      release(game, action);
    }
  });
};

describe('the Siege Brute in his fight', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('comes down in the court of the Great Tree, and no raider comes after him', () => {
    const game = meetSiegeBrute();
    expect(game.arena).toMatchObject({ left: arena, right: court.right });
    runTicks(game, 1300);
    expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
  });

  it('cannot be hurt while he comes down', () => {
    const game = meetSiegeBrute();
    const { boss, player } = game;
    stand(game, player, arena + 200);
    for (let i = 0; i < 90; i++) {
      (i % 8 ? release : press)(game, 'light');
      runTicks(game, 1);
      heal(game);
    }

    expect(boss.hp).toBe(boss.maxHp);
  });

  it.each([
    ['siegeHammer', [HAMMER.lock, HAMMER.lands], { ticks: HAMMER.lands + 4 }],
    ['siegeCrush', [CRUSH.lock - 10, CRUSH.lands], { ticks: CRUSH.lands + 4 }],
  ])('%s hits who stands still, and misses who walks off its mark', (move, span, { ticks }) => {
    const where = { offset: 200, from: 290, ticks };
    expect(playMove(duelWithSiegeBrute(), move, where)).toBeGreaterThan(0);

    const game = duelWithSiegeBrute();
    expect(playMove(game, move, { ...where, steer: hold(game, 'left', [span]) })).toBe(0);
  });

  it('his gun hits who stands still, and misses who jumps each burst', () => {
    const where = { offset: 150, from: 310, ticks: GUN.over };
    expect(playMove(duelWithSiegeBrute(), 'siegeGun', where)).toBeGreaterThan(0);

    const game = duelWithSiegeBrute();
    const jumps = GUN.bursts.map((burst) => [burst + 10, burst + 32]);
    expect(playMove(game, 'siegeGun', { ...where, steer: hold(game, 'jump', jumps) })).toBe(0);
  });

  it('his charge runs down who stands still, and goes under who jumps it', () => {
    const where = { offset: 180, from: 310, ticks: CHARGE.over };
    expect(playMove(duelWithSiegeBrute(), 'siegeCharge', where)).toBeGreaterThan(0);

    const game = duelWithSiegeBrute();
    const jump = hold(game, 'jump', [[CHARGE.runs + 12, CHARGE.runs + 34]]);
    expect(playMove(game, 'siegeCharge', { ...where, steer: jump })).toBe(0);
    expect(game.boss.move.id).toBe('siegeSpent');
  });

  it('never sets a foot in the stairs, however far he runs', () => {
    const game = duelWithSiegeBrute();
    playMove(game, 'siegeCharge', { offset: 20, from: 300, ticks: CHARGE.over });
    expect(game.boss.x - arena).toBeGreaterThan(STAIRS + 30);
    expect(game.boss.x - arena).toBeLessThan(STAIRS + 60);
  });

  it('leaves room to stand between two of his bombs, each marked from the moment it flies', () => {
    const game = duelWithSiegeBrute();
    const marks = new Set();
    const steer = () => game.projectiles.forEach((bomb) => marks.add(bomb));
    playMove(game, 'siegeBombs', { offset: 200, from: 310, ticks: lengthOf('siegeBombs'), steer });
    const spots = [...marks].filter(({ kind }) => kind === 'siegeBomb').map(({ to }) => to.x);
    expect(spots).toHaveLength(3);
    spots.sort((first, second) => first - second);
    spots.slice(1).forEach((x, i) => expect(x - spots[i]).toBe(BOMB_AT.apart));
    expect(BOMBS.first).toBeGreaterThan(BOMBS.tips);
  });

  it('sends a wave along the floor from his fist, which a jump clears', () => {
    const game = duelWithSiegeBrute();
    const where = { offset: 150, from: 310, ticks: 130 };
    const waves = [];
    const walksOff = hold(game, 'left', [[HAMMER.lock, HAMMER.lands]]);
    const steer = (tick) => {
      walksOff(tick);
      waves.push(
        ...game.projectiles.filter(({ kind, time }) => kind === 'siegeWave' && time === 1),
      );
    };
    expect(playMove(game, 'siegeHammer', { ...where, steer })).toBeGreaterThan(0);
    expect(waves).toHaveLength(1);
    expect(waves[0].direction).toBe(-1);
  });
});
