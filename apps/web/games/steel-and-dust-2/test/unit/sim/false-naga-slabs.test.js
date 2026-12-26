import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { SLAB_TICKS, slabTilt } from '../../../src/sim/hazards/false-naga-slab.js';
import { SLAB_COMES, setSlab, slabUnder } from '../../../src/sim/hazards/false-naga-slab-back.js';
import { runTicks } from '../../support/test-game.js';
import { across, playMove, itIsUp, shotsOf } from '../../support/false-naga-game.js';

const { slabsGo } = ENEMY_MOVES;
const slabsOf = (game) =>
  game.terrain.platforms.filter(({ kind }) => kind === 'npPoolSlab28').map(({ x }) => x);

describe('the slabs and the stones', () => {
  it('stand at both ends until its drones carry them off, and are back on the next run', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    expect(slabsOf(game)).toEqual([across(0), across(172)]);

    playMove(game, boss, 'slabsGo', slabsGo.takesSlabs + 2);
    expect(slabsOf(game)).toEqual([]);
    expect(shotsOf(game, 'falseNagaSlab')).toHaveLength(2);
    expect(slabsOf(itIsUp().game)).toHaveLength(2);
  });

  it('go up on its drones, tilt step by step and fall into the pools, and leave their beds open', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, 'slabsGo', slabsGo.takesSlabs + 2);
    const [slab] = shotsOf(game, 'falseNagaSlab').filter(({ direction }) => direction > 0);
    const from = slab.from.y;
    const rows = [];
    for (let i = 0; i < SLAB_TICKS + 2; i++) {
      runTicks(game, 1);
      rows.push(slab.y);
    }

    expect(Math.min(...rows)).toBeLessThan(from - 10);
    expect(rows.at(-1)).toBeGreaterThan(from + 36);
    expect(slab.x).toBeGreaterThan(across(214));
    expect([0, 30, 50, 62, 80, 94].map(slabTilt)).toEqual([0, 1, 2, 6, 2, 6]);
    expect(shotsOf(game, 'falseNagaSlab')).toEqual([]);
    expect(shotsOf(game, 'falseNagaSocket').map(({ x }) => x)).toEqual([across(14), across(186)]);
  });

  it('open the paving at its ends: the pool comes up there at every blow of its tail after it', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    playMove(game, boss, 'bladeTail', 60);
    expect(shotsOf(game, 'falseNagaColumn')).toEqual([]);

    playMove(game, boss, 'slabsGo', slabsGo.takesSlabs + 12);
    game.projectiles = [];
    playMove(game, boss, 'bladeTail', 40);
    const spouts = shotsOf(game, 'falseNagaColumn');
    expect(spouts.map(({ x }) => x)).toEqual([across(14), across(186)]);
    expect(spouts.every(({ time }) => time < -10)).toBe(true);
  });

  it('are the same two that come back, set down side by side across the right pool', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    const looks = game.terrain.platforms.filter(({ x }) => x >= across(0)).map(({ art }) => art);
    playMove(game, boss, 'slabsGo', slabsGo.takesSlabs + 90);
    game.fighters = game.fighters.filter((fighter) => fighter !== boss);
    [0, 1].forEach((i) => setSlab(game, boss, i));
    runTicks(game, SLAB_COMES + 1);

    const laid = game.terrain.platforms.filter(({ x }) => x >= across(200));
    expect(laid.map(({ art }) => art)).toEqual(looks);
    expect(laid.map(({ x, width }) => [x - across(0), width])).toEqual([
      [200, 32],
      [232, 32],
    ]);
  });

  it('come up a little over their place and settle on it with a bounce', () => {
    const under = Array.from({ length: SLAB_COMES }, (_, time) => slabUnder(time));

    expect(under[0]).toBe(34);
    expect(Math.min(...under)).toBe(-7);
    expect(under.slice(45)).toContain(-2);
    expect(under.at(-1)).toBe(0);
  });
});
