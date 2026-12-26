import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { COLUMN_TELL, dryFloors } from '../../../src/sim/hazards/false-naga-columns.js';
import { isDry } from '../../../src/sim/hazards/false-naga-dry.js';
import { across, playMove, itIsUp, shotsOf } from '../../support/false-naga-game.js';
import { runTicks } from '../../support/test-game.js';

const { overload } = ENEMY_MOVES;

const BANK = 264;
const STEP = 252;
const onPaving = ({ x }) => x < across(200);
const onPavingOf = (game) => shotsOf(game, 'falseNagaColumn').filter(onPaving);

describe('the overload', () => {
  it('leaves two slots dry, and moves them on each round', () => {
    const drySlots = (round) => [0, 1, 2, 3, 4, 5].filter((slot) => isDry(slot, round));

    expect([0, 1, 2].map(drySlots)).toEqual([
      [0, 3],
      [1, 4],
      [2, 5],
    ]);
  });

  it('marks every column on the stones before the water stands up', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'overload', overload.columns.beats[0] - COLUMN_TELL + 2);

    expect(onPavingOf(game)).toHaveLength(4);
    expect(shotsOf(game, 'falseNagaColumn').every(({ time }) => time <= -30)).toBe(true);
  });

  it('boils on the bank and on the step before it as on the paving, two rounds in three', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    const { beats } = overload.columns;
    game.player.invincible = 9999;
    const wet = beats.slice(0, 3).map((beat, round) => {
      playMove(game, boss, 'overload', beat - COLUMN_TELL + 2);
      const columns = shotsOf(game, 'falseNagaColumn').filter(({ time }) => time < -10);
      game.projectiles = [];

      return { round, places: columns.filter((one) => !onPaving(one)).map(({ x }) => x) };
    });

    for (const x of [STEP, BANK + 16, BANK + 48, BANK + 80].map(across)) {
      expect(wet.filter(({ places }) => places.includes(x))).toHaveLength(2);
    }
  });

  it('spares a hero who goes from gap to gap', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 24 });
    const { hp } = game.player;
    const { beats } = overload.columns;
    playMove(game, boss, 'overload', 1);
    for (let time = 1; time < 380; time++) {
      const next = beats.findIndex((beat) => time < beat + 30);
      const round = next < 0 ? beats.length - 1 : next;
      const gap = across(24 + 32 * (round % 3));
      const step = Math.sign(gap - game.player.x) * 1.7;
      game.player.x += Math.abs(gap - game.player.x) > 2 ? step : 0;
      runTicks(game, 1);
    }

    expect(game.player.hp).toBe(hp);
  });

  it('lights the next dry slabs once the round before has fallen, and those only', () => {
    const { game } = itIsUp({ at: 'middle' });
    const { columns } = overload;
    const litAt = (time) =>
      dryFloors(game, columns, time)[0].stretches.flatMap(({ lit }, slot) =>
        lit === 1 ? [slot] : [],
      );
    const [first, second] = columns.beats;

    expect(litAt(0)).toEqual([]);
    expect(litAt(first - 1)).toEqual([0, 3]);
    expect(litAt(first + 20)).toEqual([0, 3]);
    expect(litAt(second - 1)).toEqual([1, 4]);
    expect(litAt(columns.beats.at(-1) + 70)).toEqual([]);
  });

  it('stands the water up behind it where it stands, and runs its last round back', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    const { beats } = overload.columns;
    game.player.invincible = 9999;
    playMove(game, boss, 'overload', beats[0] - COLUMN_TELL + 2);
    const inOrder = (columns) =>
      columns.sort((one, other) => one.x - other.x).map(({ time }) => time);
    const first = inOrder(onPavingOf(game));

    const near = onPavingOf(game).filter(({ x }) => Math.abs(x - boss.x) < 40);
    expect(near.length).toBeGreaterThan(0);
    expect(near.every(({ behind }) => behind)).toBe(true);
    game.projectiles = [];
    runTicks(game, beats.at(-1) - beats[0]);
    const last = inOrder(onPavingOf(game).filter(({ time }) => time < -30));
    expect(first).toEqual([...first].sort((one, other) => other - one));
    expect(last).toEqual([...last].sort((one, other) => one - other));
    expect(beats.at(-1) - beats.at(-2)).toBeLessThan(beats[1] - beats[0]);
  });
});

describe('the hum before it', () => {
  it('rises as it comes up, and again before every round but the first', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle', hero: 24 });
    const { beats } = overload.columns;
    game.player.invincible = 9999;
    heard.length = 0;
    playMove(game, boss, 'overload', beats[0]);
    expect(heard).toContain('falseNagaOverloads');
    expect(heard).not.toContain('falseNagaHeats');
    runTicks(game, beats.at(-1) - beats[0]);
    expect(heard.filter((key) => key === 'falseNagaHeats')).toHaveLength(beats.length - 1);
  });
});
