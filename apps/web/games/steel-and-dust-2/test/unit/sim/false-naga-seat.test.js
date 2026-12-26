import { describe, expect, it } from 'vitest';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { COMES_ROUND } from '../../../src/sim/bosses/false-naga-seat.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { runTicks } from '../../support/test-game.js';
import { PLACE, playMove, itIsUp } from '../../support/false-naga-game.js';

const PAVING = 136;

const seen = (boss) => ({
  frame: enemyAnimation(boss, ENEMY_SPRITES[boss.def.sprite]).join(' '),
  seat: { ...boss.pool.seat },
});

function watch(game, boss, id, ticks) {
  startMove(game, boss, id);
  const shown = [seen(boss)];
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    shown.push(seen(boss));
  }

  return shown;
}

const furthest = (shown, axis) =>
  Math.max(...shown.slice(1).map(({ seat }, i) => Math.abs(seat[axis] - shown[i].seat[axis])));

describe('where the drawings of the False Naga hang', () => {
  for (const at of Object.keys(PLACE)) {
    it(`goes nowhere in a jump as one takes the place of another at its ${at} place`, () => {
      const { game, boss } = itIsUp({ at, hero: 130 });
      const tailAndRest = watch(game, boss, 'bladeTail', 230);
      const bite = watch(game, boss, 'falseNagaBite', 90);

      for (const shown of [tailAndRest, bite]) {
        expect(furthest(shown, 'x')).toBeLessThanOrEqual(2);
        expect(furthest(shown, 'y')).toBeLessThanOrEqual(2);
      }
    });
  }

  it('shows the bow of its tail long before it falls, and its neck on the stones after it', () => {
    const { game, boss } = itIsUp({ at: 'left', hero: 190 });
    game.player.invincible = 9999;
    const names = watch(game, boss, 'bladeTail', 250).map(({ frame }) => frame);
    const order = [...new Set(names)];
    const rests = order.indexOf('rest 0');

    expect(order.slice(0, rests).filter((name) => name !== 'rise 1')).toEqual([
      'idle 1',
      'slap 0',
      'slap 1',
      'slap 2',
      'slap 3',
      'slap 4',
      'bite 4',
    ]);

    const { slaps } = ENEMY_MOVES.bladeTail;
    expect(names.filter((name) => name === 'slap 3').length).toBeGreaterThan(20);
    expect(names.indexOf('slap 4')).toBe(slaps - 1);
    expect(names.filter((name) => name === 'slap 4').length).toBeGreaterThan(14);
    expect(names.lastIndexOf('slap 0')).toBeGreaterThan(names.lastIndexOf('slap 3'));
    expect(order.some((name) => name === 'idle 0')).toBe(true);

    expect(order.slice(rests).slice(0, 4)).toEqual(['rest 0', 'rest 1', 'rest 2', 'rest 3']);
    expect(names.lastIndexOf('rest 4')).toBeGreaterThan(names.lastIndexOf('rest 3'));
  });

  it('keeps its vents open while a dark hero stands before them, so that he is seen', () => {
    const [close, away] = [100, 60].map((hero) => {
      const { game, boss } = itIsUp({ at: 'middle', hero });
      game.player.invincible = 9999;
      boss.facing = -1;

      return watch(game, boss, 'overheats', 90).map(({ frame }) => frame);
    });

    expect(close).toContain('rest 2');
    expect(close).not.toContain('rest 3');
    expect(away).toContain('rest 3');
  });

  it('lifts its head from the stones by degrees, and straightens up over more than one drawing', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 190 });
    const names = watch(game, boss, 'overheats', 150).map(({ frame }) => frame);
    const wakes = [...new Set(names.slice(names.indexOf('rest 5')))];

    expect(wakes.slice(0, 4)).toEqual(['rest 5', 'rest 4', 'rise 5', 'idle 0']);
  });

  it('goes from its blow into its rest without a turn, though the hero has got behind it', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 170 });
    const names = watch(game, boss, 'bladeTail', 140).map(({ frame }) => frame);

    expect(names.slice(names.indexOf('slap 3'))).not.toContain('rise 1');
  });

  it('has its blades in the stones as they land', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    const { slaps } = playMove(game, boss, 'bladeTail', 53);
    runTicks(game, slaps - boss.moveTime + 1);

    expect(seen(boss).frame).toBe('slap 4');
    expect(Math.abs(boss.pool.seat.y - PAVING)).toBeLessThanOrEqual(2);
  });

  it('is flung back by a blow first, and finds itself again after it', () => {
    const { boss } = itIsUp({ at: 'middle' });
    Object.assign(boss, { state: 'hurt', move: null });
    const reels = [20, 11, 6, 1].map((left) => {
      boss.stateTime = left;

      return seen(boss).frame;
    });

    expect(reels).toEqual(['hurt 0', 'hurt 1', 'hurt 1', 'hurt 2']);
  });

  it('comes about with its hood shut, and is the other way round after it', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    runTicks(game, 10);
    expect(boss.facing).toBe(-1);
    playMove(game, boss, 'droneCall', 3);
    expect([boss.facing, seen(boss).frame]).toEqual([1, 'rise 1']);
    runTicks(game, COMES_ROUND);

    expect(seen(boss).frame).toMatch(/^call/);
  });
});
