import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../src/art/fx-colors.js';
import { BOSS_KITS } from '../../../src/data/enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { PLACE, atTheIsland, playMove, itIsUp } from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const kit = BOSS_KITS.falseNaga;
const LONGEST_WAIT = 150;
const HEAVY = { damage: 20, hitstop: 0, hitstun: 20, knockback: [5, -2] };
// what it only passes through on its way to the next thing it does
const BETWEEN = new Set(['deepGlide', 'falseNagaBite', 'falseNagaPeck', 'ventsBlow']);

function strike(game, boss, move = HEAVY) {
  Object.assign(boss, { invincible: 0 });

  return applyHit(game, { attacker: game.player, target: boss, move, x: boss.x, y: boss.y - 30 });
}

// the moves it begins, and the longest it stood or swam between one it strikes with and the next
function watch(game, boss, { ticks, until = () => false }) {
  const begun = [];
  let waited = 0;
  let longest = 0;
  for (let i = 0; i < ticks && !until(begun); i++) {
    const before = boss.move;
    runTicks(game, 1);
    game.player.hp = game.player.maxHp;
    game.player.invincible = 9;
    const { move } = boss;
    if (move && move !== before) {
      begun.push(move.id);
    }

    waited = move && move.id !== 'deepGlide' ? 0 : waited + 1;
    longest = Math.max(longest, waited);
  }

  return { begun: begun.filter((id) => !BETWEEN.has(id)), longest };
}

function untilUp({ game, boss }) {
  while (boss.surfacing > 0) {
    runTicks(game, 1);
  }
}

describe("the order of the False Naga's fight", () => {
  beforeEach(() => {
    Math.random = seededRandom(97);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it('shows the blow of its tail and the rest after it within its first two moves', () => {
    const island = atTheIsland();
    untilUp(island);
    const { begun } = watch(island.game, island.boss, { ticks: 900 });

    expect(begun.slice(0, 3)).toEqual(['hotShots', 'bladeTail', 'overheats']);
  });

  it.each([1, 7, 23])('never leaves the hero waiting long (%i)', { timeout: 30000 }, (seed) => {
    Math.random = seededRandom(seed);
    const island = atTheIsland({ hero: 60 });
    untilUp(island);

    const { longest } = watch(island.game, island.boss, { ticks: 2400 });
    expect(longest).toBeLessThanOrEqual(LONGEST_WAIT);
  });

  it(
    'rests behind the paving while the slabs stand, so that none is before its head',
    { timeout: 30000 },
    () => {
      const island = atTheIsland({ hero: 170 });
      const { game, boss } = island;
      untilUp(island);
      const places = new Set();
      watch(game, boss, {
        ticks: 2400,

        until: () => {
          if (boss.move?.id === 'overheats') {
            places.add(Math.round((boss.pool.seat.x - PLACE.left) / 10) * 10);
          }

          return false;
        },
      });

      expect(places.size).toBeGreaterThan(0);
      expect(Math.max(...places)).toBeLessThan(PLACE.right - PLACE.left - 40);
    },
  );

  it(
    'turns at 60%: the slabs go, a wave, drones from both ends, two leaps, then the overload',
    { timeout: 30000 },
    () => {
      const { game, boss } = itIsUp({ at: 'middle' });
      boss.ai.cooldown = 20;
      boss.hp = boss.maxHp * 0.3;
      const { begun } = watch(game, boss, {
        ticks: 3000,
        until: (moves) => moves.at(-1) === 'burntOut',
      });

      expect(begun).toEqual([
        'slabsGo',
        'bladeTail',
        'overheats',
        'droneCalls',
        'leapCalls',
        'leapOut',
        'leapBack',
        'poolLeap',
        'leapRise',
        'overload',
        'burntOut',
      ]);
    },
  );

  it('gives every beat between the turn and the overload a part of its health of its own', () => {
    const { due, kept, part } = kit.marks;
    const parts = due.slice(1).map((mark, i) => due[i] - mark);

    expect(due[0]).toBe(kit.phaseTwo.below);
    expect(due.at(-1)).toBe(kit.ultimate.below);
    expect(due).toHaveLength(kit.beats.turned.length + 2);
    expect(Math.min(...parts)).toBeGreaterThanOrEqual(0.069);
    expect(Math.max(...parts)).toBeLessThanOrEqual(0.1);
    expect(part).toBeGreaterThanOrEqual(0.05);
    for (const shares of Object.values(kept)) {
      expect(shares).toHaveLength(due.length);
      expect(shares).toEqual([...shares].sort((first, second) => second - first));
    }
  });

  const struckDown = ({ game, boss }, blows = 60) => {
    for (let i = 0; i < blows; i++) {
      strike(game, boss, { ...HEAVY, damage: 9 });
    }

    return boss.hp / boss.maxHp;
  };

  it('is never knocked out before it has turned and overloaded', () => {
    const island = itIsUp({ at: 'middle' });
    const { game, boss } = island;
    expect(struckDown(island)).toBeGreaterThan(kit.ultimate.below);
    boss.ai.cooldown = 0;
    Object.assign(boss, { state: 'idle', move: null });
    runTicks(game, 2);
    expect(boss.move.id).toBe('slabsGo');
    boss.ai.beats.next = kit.beats.turned.length;
    expect(struckDown(island)).toBeCloseTo(kit.marks.kept.beat.at(-1), 2);
    expect(boss.state).not.toBe('ko');
    boss.ai.beats.last = true;
    struckDown(island);

    expect(boss.state).toBe('ko');
  });

  const beat = (next) => ({ next, turned: true, last: false, from: null, stoodWith: null });

  it.each([
    ['calm', { ...beat(0), turned: false }, 0.6],
    ['after its tail', beat(1), 0.45],
    ['after its leaps', beat(3), 0.3],
  ])('takes every blow double at rest, and says so, %s', (_, beats, from) => {
    const { game, boss } = itIsUp({ at: 'middle' });
    boss.hp = Math.ceil(boss.maxHp * from) + 1;
    boss.ai.beats = beats;
    playMove(game, boss, 'overheats', 20);
    for (let i = 0; i < 2; i++) {
      const { hp } = boss;
      strike(game, boss, { ...HEAVY, damage: 14 });

      expect(hp - boss.hp).toBe(28);
      expect(game.floaters.at(-1).text).toBe('28');
    }
  });

  it('is not held in its stagger by blow after blow: it steadies, and answers', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    boss.ai.cooldown = 0;
    boss.ai.beats = beat(1);
    let ticks = 0;
    for (; ticks < 200 && !boss.move; ticks++) {
      if (ticks % 10 === 0) {
        strike(game, boss, { ...HEAVY, damage: 14 });
        boss.hp = boss.maxHp;
      }

      runTicks(game, 1);
    }

    expect(ticks).toBeGreaterThan(30);
    expect(ticks).toBeLessThan(90);
  });

  it('goes on to the next beat at once when it is struck down to its mark', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    boss.ai.beats = beat(2);
    boss.hp = boss.maxHp * kit.marks.due[3];
    runTicks(game, 3);

    expect(boss.move?.id).toBe('leapCalls');
  });

  it('shows a blow it may not be hurt by yet: a few sparks off its plates, a dull sound, no number', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle' });
    boss.ai.beats = beat(1);
    boss.hp = Math.floor(boss.maxHp * kit.marks.due[3]);
    heard.length = 0;
    const { hp } = boss;
    const numbers = game.floaters.length;
    game.particles.length = 0;
    strike(game, boss);

    expect(boss.hp).toBe(hp);
    expect(game.floaters).toHaveLength(numbers);
    expect(game.particles.length).toBeGreaterThan(0);
    expect(game.particles.some(({ color }) => color === FX_COLORS.falseNagaSpark)).toBe(true);
    expect(heard).toContain('falseNagaPlate');
    expect(heard).not.toContain('blade');
  });

  it('answers as soon as it can when it is struck between two moves', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    runTicks(game, 5);
    expect(boss.move).toBe(null);
    strike(game, boss);
    while (boss.state !== 'idle') {
      runTicks(game, 1);
    }

    runTicks(game, 3);
    expect(boss.move?.id).toBe('hotShots');
  });
});

describe('its duel', () => {
  it('is its own alone: no raider comes to it', () => {
    const { game } = itIsUp({ at: 'middle' });
    game.player.invincible = 9999;
    runTicks(game, 1000);

    expect(game.fighters.filter(({ side }) => side === 'enemy')).toHaveLength(1);
  });

  it('is played from beats that are all moves of its own', () => {
    for (const id of Object.values(kit.beats).flat()) {
      expect(ENEMY_MOVES[id], id).toBeDefined();
    }
  });
});
