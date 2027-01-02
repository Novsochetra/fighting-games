import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HOP, SHOT, THRUST } from '../../../src/data/enemies/prism-hunter-beats.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { playBySigns } from '../../support/prism-hunter-bot.js';
import {
  at,
  duelWithPrismHunter,
  FLOOR,
  heal,
  LEDGE_UP,
  meetPrismHunter,
  playMove,
  runUntil,
} from '../../support/prism-hunter-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const DART = 'hunterDart';
const STRIKES_STANDING = [
  ['hunterThrust', { hero: 200 }],
  ['hunterLowBeam', {}],
  ['hunterTwoBeams', {}],
  ['hunterShot', {}],
  ['hunterLeap', {}],
  ['hunterDarts', {}],
  ['hunterCage', {}],
];

// how he stands up on the ledge at the left, whatever throws him about
const onLedge = (game) => () => {
  const { player } = game;
  if (player.state === 'idle') {
    Object.assign(player, { x: at(60), y: FLOOR - LEDGE_UP, airborne: false, vy: 0 });
  }
};

describe('each move of the Prism Hunter', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(STRIKES_STANDING)('%s strikes who stands still', (move, where) => {
    expect(playMove(duelWithPrismHunter(), move, where)).toBeGreaterThan(0);
  });

  it.each(STRIKES_STANDING)('%s lets go by who heeds its sign', (move, where) => {
    const game = duelWithPrismHunter();
    const steer = (tick) => playBySigns(game, tick);
    expect(playMove(game, move, { ...where, steer })).toBe(0);
  });

  it('the lance is jumped as well, or run past once he no longer turns', () => {
    const game = duelWithPrismHunter();
    const thrust = { ticks: THRUST.over, hero: 228 };
    const jumps = (tick) => tick === THRUST.lock && press(game, 'jump');
    expect(playMove(game, 'hunterThrust', { ...thrust, steer: jumps })).toBe(0);

    const runs = (tick) => tick === THRUST.lock && press(game, 'right');
    expect(playMove(game, 'hunterThrust', { ...thrust, steer: runs })).toBe(0);
  });

  it.each(['hunterThrust', 'hunterTwoBeams', 'hunterLeap', 'hunterDarts', 'hunterCage'])(
    '%s reaches who stays up on a ledge',
    (move) => {
      const game = duelWithPrismHunter();
      const steer = onLedge(game);
      steer();
      expect(playMove(game, move, { hero: 60, hunter: 150, steer })).toBeGreaterThan(0);
    },
  );

  it('the low beam goes under who stands on a ledge', () => {
    const game = duelWithPrismHunter();
    expect(playMove(game, 'hunterLowBeam', { hero: 60, steer: onLedge(game) })).toBe(0);
  });

  it('the darts stop at a ledge, over the head of who stands under it', () => {
    const game = duelWithPrismHunter();
    const floors = new Set();
    const look = () =>
      game.projectiles
        .filter(({ kind, x }) => kind === 'hunterDart' && x < at(102) && x > at(18))
        .forEach(({ floor }) => floors.add(floor));
    playMove(game, 'hunterDarts', { hero: 60, steer: look });
    expect([...floors]).toEqual([FLOOR - LEDGE_UP]);
    expect(game.player.hp).toBe(game.player.maxHp);
  });
});

describe('the Prism Hunter in his fight', () => {
  it('sleeps till a hero comes, and cannot be hurt before he stands', () => {
    const game = meetPrismHunter();
    const { boss, player } = game;
    stand(game, player, at(12));
    runTicks(game, 200);
    expect(boss.move.id).toBe('hunterSleeps');

    stand(game, player, boss.x - 30);
    for (let i = 0; i < 120; i++) {
      (i % 8 ? release : press)(game, 'light');
      runTicks(game, 1);
    }

    expect(boss.move.id).toBe('hunterRises');
    expect(boss.hp).toBe(boss.maxHp);
  });

  it('takes a place on the floor by himself on a road that gives him none', () => {
    const game = meetPrismHunter({ waits: false });
    runUntil(game, () => game.boss.move?.id === 'hunterRises');
    expect(game.boss.x).toBeGreaterThan(at(200));
    expect(game.boss.y).toBe(FLOOR);
  });

  it('is thrown onto his knee by his own light when a low mirror of his shot is struck', () => {
    const game = duelWithPrismHunter();
    const { boss } = game;
    const isThere = () => game.projectiles.some(({ kind }) => kind === 'hunterMirror');
    const steer = (tick) => isThere() && playBySigns(game, tick);
    const before = boss.hp;
    playMove(game, 'hunterShot', { ticks: HOP.over + SHOT.fires, steer });
    expect(boss.move.id).toBe('hunterStruck');
    expect(boss.hp).toBe(before - 30);
    expect(boss.duel.mirrors.filter(({ isCracked }) => isCracked)).toHaveLength(1);
    runUntil(game, () => boss.move.id !== 'hunterStruck');
    expect(boss.duel.mirrors.every(({ isCracked }) => !isCracked)).toBe(true);
  });

  it('has darts that a blade breaks as they fall', () => {
    const game = duelWithPrismHunter();
    const { player } = game;
    const words = new Set();
    let dart = null;
    playMove(game, 'hunterDarts', {
      hero: 120,

      steer: () => {
        dart ??= game.projectiles.filter(({ kind }) => kind === DART)[1];
        game.floaters.forEach(({ text }) => words.add(text));
        if (dart && dart.time <= dart.waits) {
          Object.assign(player, { x: dart.x - 16, facing: 1 });
        }

        (dart?.time === dart?.waits + 4 ? press : release)(game, 'light');
      },
    });
    expect(words).toContain('broken!');
  });

  it('takes twice as much while he kneels', () => {
    const lostIn = (move) => {
      const game = duelWithPrismHunter();
      const { boss } = game;
      const hits = (tick) => (tick === 20 ? press : release)(game, 'light');
      playMove(game, move, { ticks: 40, hero: 236, hunter: 262, steer: hits });

      return boss.maxHp - boss.hp;
    };

    expect(lostIn('hunterKneels')).toBeGreaterThanOrEqual(lostIn('hunterStands') * 2);
  });

  it('leaps at the hero he does not look at', () => {
    const game = duelWithPrismHunter({ partner: 'ember' });
    const [near, far] = heroesOf(game);
    stand(game, near, at(230));
    stand(game, far, at(80));
    game.boss.x = at(280);
    startMove(game, game.boss, 'hunterLeap');
    runUntil(game, () => heroesOf(game).some(({ hp, maxHp }) => hp < maxHp), 90);
    expect(far.hp).toBeLessThan(far.maxHp);
    heal(game);
  });
});
