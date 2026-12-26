import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { isUnnamed } from '../../../src/sim/bosses/false-naga-rise.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { LOOT_TIME } from '../../../src/data/loot.js';
import { highestSurfaceAt } from '../../../src/data/missions/terrain.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import {
  PLACE,
  across,
  atTheIsland,
  playMove,
  itIsUp,
  shotsOf,
} from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const REACH = 26;
const PUNCH_EVERY = 24;
const JUMP_EVERY = 18;

function untilUp(game, boss) {
  for (let i = 0; boss.surfacing > 0 && i < 500; i++) {
    runTicks(game, 1);
  }
}

// a hero who keeps beside the False Naga and strikes, never past the paving's right end, and jumps
// back over the pool from the far bank
function fightOn(game, hero, { input, beat }) {
  const { boss } = game;
  const goal = Math.min(across(194), boss.x);
  const gap = goal - hero.x;
  input.held.left = gap < -REACH;
  input.held.right = gap > REACH;
  if (hero.x > across(204) && game.tickCount % JUMP_EVERY === 0) {
    input.pressed.jump = true;
  }

  if (Math.abs(boss.x - hero.x) < REACH + 14 && game.tickCount % beat === 0) {
    input.pressed.light = true;
  }

  hero.hp = hero.maxHp;
}

function fight(game, { most }) {
  const heroes = [game.player, game.partner].filter(Boolean);
  const inputs = [game.input, game.coop?.input];
  const beat = PUNCH_EVERY * heroes.length;

  const moves = new Set();
  let away = 0;
  let longest = 0;
  let ticks = 0;
  while (game.boss.state !== 'ko' && ticks < most) {
    heroes.forEach((hero, i) => fightOn(game, hero, { input: inputs[i], beat }));

    runTicks(game, 1);
    ticks++;
    moves.add(game.boss.move?.id);
    away = hurtBox(game.boss) ? 0 : away + 1;
    longest = Math.max(longest, away);
  }

  return { moves, longest };
}

function yieldOut(game, boss) {
  const seen = [];
  for (let i = 0; i < 1300 && !game.clearTime; i++) {
    runTicks(game, 1);
    if (seen.at(-1) !== boss.yielding.phase) {
      seen.push(boss.yielding.phase);
    }
  }

  return seen;
}

describe('the Island, where the False Naga rises', () => {
  beforeEach(() => {
    Math.random = seededRandom(2511);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is quiet first, then a dark shape under the water, then it stands in the open pool', () => {
    const { game, boss, heard } = atTheIsland();

    expect(boss.kind).toBe('falseNaga');
    expect(hurtBox(boss)).toBeNull();
    runTicks(game, 50);
    expect(boss.pool.swim).toBeNull();
    expect(heard).not.toContain('boom');
    runTicks(game, 30);
    expect(boss.pool.swim).not.toBeNull();
    untilUp(game, boss);
    expect(heard).toEqual(
      expect.arrayContaining(['splash', 'falseNagaRises', 'falseNagaWakes', 'falseNagaOpens']),
    );
    expect(boss.x).toBeCloseTo(PLACE.right, 0);
    runTicks(game, 2);
    expect(hurtBox(boss)).not.toBeNull();
  });

  it('is told its name only once it is up and its hood is open, and strikes after that', () => {
    const { game, boss } = atTheIsland();
    const wasNamed = () => game.banner?.text === 'False Naga';
    let named = null;
    let up = null;
    for (let i = 0; i < 400 && !boss.move; i++) {
      runTicks(game, 1);
      up ??= boss.pool.sunk === 0 ? i : null;
      named ??= wasNamed() ? i : null;
      expect(isUnnamed(boss)).toBe(named === null);
    }

    expect(named - up).toBeGreaterThan(20);
    expect(boss.move.id).not.toBe('deepGlide');
    expect(wasNamed()).toBe(false);
  });

  it.each([
    ['one hero', false],
    ['two heroes', true],
  ])(
    'is fought to the end by %s from the paving alone',
    (_, two) => {
      const { game, boss } = atTheIsland({ two });
      untilUp(game, boss);
      const { moves, longest } = fight(game, { most: 9000 });

      expect(boss.state).toBe('ko');
      expect(longest).toBeLessThan(300);
      for (const id of ['bladeTail', 'overheats', 'droneCall', 'overload', 'burntOut']) {
        expect(moves, id).toContain(id);
      }
    },
    60000,
  );

  it.each(['left', 'middle', 'right'])('breaks the same way at the %s', (at) => {
    const { game, boss, heard } = itIsUp({ at });
    knockOut(game, boss, 1);
    const seen = yieldOut(game, boss);

    expect(seen).toEqual([
      'falseNagaStops',
      'falseNagaJolts',
      'falseNagaDarkens',
      'falseNagaFalls',
      'falseNagaLies',
      'falseNagaSlides',
      'falseNagaFrees',
      'rest',
    ]);
    expect(heard).not.toContain('voiceBossKo');
  });

  it('finishes its arc into the far pool when struck out of its leap, and comes up there', () => {
    const { game, boss } = itIsUp({ at: 'right' });
    game.player.invincible = 9999;
    playMove(game, boss, 'leapCall', ENEMY_MOVES.leapCall.startup + 100);
    while (boss.move?.id !== 'poolLeap' || boss.moveTime < 20) {
      runTicks(game, 1);
    }

    const { x, y } = boss;
    knockOut(game, boss, 1);
    const [way, after] = [[], []];
    for (let i = 0; i < 160; i++) {
      runTicks(game, 1);
      (boss.yielding.phase === 'falseNagaStops' ? way : after).push(boss.x);
    }

    expect(y).toBeLessThan(120);
    expect(Math.max(...way)).toBeLessThanOrEqual(x);
    expect(way.at(-1)).toBeCloseTo(across(118), 0);
    expect(after.at(-1)).toBeCloseTo(PLACE.middle, 0);
    expect(boss.y).toBe(136);
    expect(yieldOut(game, boss).at(-1)).toBe('rest');
  });

  it('has the freed water bring its chest up onto the paving, with time to fetch what is in it', () => {
    const { game, boss } = itIsUp({ at: 'right' });
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaFrees') {
      runTicks(game, 1);
      expect(game.chests).toEqual([]);
    }

    let highest = 136;
    while (boss.yielding.phase !== 'rest') {
      runTicks(game, 1);
      highest = Math.min(highest, game.chests[0]?.y ?? 136);
    }

    const [chest] = game.chests;
    expect(chest.x).toBeCloseTo(across(98), 0);
    expect(chest.y).toBe(136);
    expect(highest).toBeGreaterThan(120);
    expect(shotsOf(game, 'falseNagaChest')).toEqual([]);
    expect(game.lootTime).toBeGreaterThan(0);
    expect(game.lootTime).toBeLessThan(LOOT_TIME.limit / 2);
  });

  it('has the slabs lie across the right pool in the end, a walk to the door', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    knockOut(game, boss, 1);
    yieldOut(game, boss);
    const rows = [204, 215, 230, 245, 262].map((offset) =>
      highestSurfaceAt(game.terrain, across(offset)),
    );

    expect(rows).toEqual([144, 144, 144, 144, 144]);
    expect(groundAt(game.terrain, across(270))).toBe(152);
  });
});
