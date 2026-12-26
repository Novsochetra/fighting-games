import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { LEAP_DRAWN } from '../../../src/data/enemies/moves/false-naga-leaps.js';
import { ENTERS, GONE } from '../../../src/data/enemies/moves/false-naga-shows.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { circleAt, depthAt } from '../../../src/sim/bosses/false-naga-timeline.js';
import { waterAtIt } from '../../../src/sim/bosses/false-naga-places.js';
import { runTicks } from '../../support/test-game.js';
import { PLACE, across, playMove, itIsUp } from '../../support/false-naga-game.js';

const MOST_OUT_OF_REACH = 300;
// while it goes over in a whole bow, and no longer stands up out of one pool or goes down into the other
const STANDS_STILL = LEAP_DRAWN.filter(({ high }) => high.every((row) => row === 0));
const BOW = { from: STANDS_STILL[0].at, until: STANDS_STILL[STANDS_STILL.length - 1].at };

describe('the timelines of its moves', () => {
  it('ease it down from mark to mark, and leave it at the last', () => {
    const marks = [
      [0, 0],
      [10, 40],
      [20, 40],
    ];

    expect(depthAt(marks, 0)).toBe(0);
    expect(depthAt(marks, 5)).toBe(20);
    expect(depthAt(marks, 15)).toBe(40);
    expect(depthAt(marks, 99)).toBe(40);
  });

  it('take the dark shape round and back to where it began', () => {
    const circles = { from: 0, until: 80, times: 2 };

    expect(circleAt(circles, 0).aside).toBeCloseTo(0);
    expect(circleAt(circles, 10).aside).toBeGreaterThan(20);
    expect(circleAt(circles, 30).aside).toBeLessThan(-20);
    expect(circleAt(circles, 80).aside).toBeCloseTo(0);
  });

  it('take it round as wide as a move asks', () => {
    const circles = { from: 0, until: 80, times: 1, wide: 40 };

    expect(circleAt(circles, 20).aside).toBeCloseTo(40);
    expect(circleAt(circles, 60).aside).toBeCloseTo(-40);
  });

  it('take it no further round on the other side than a move asks', () => {
    const circles = { from: 0, until: 80, times: 1, wide: 40, astern: 10 };

    expect(circleAt(circles, 20).aside).toBeCloseTo(40);
    expect(circleAt(circles, 60).aside).toBeCloseTo(-10);
  });
});

describe('the False Naga going from place to place', () => {
  it('goes under, is only a dark shape in the deep, and comes up beside the hero', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    playMove(game, boss, 'deepGlide', 40);

    expect(hurtBox(boss)).toBeNull();
    expect(boss.pool.swim).not.toBeNull();
    runTicks(game, 72);
    expect(boss.x).toBeCloseTo(PLACE.left);
    expect(boss.pool).toMatchObject({ swim: null, sunk: 0 });
    expect(hurtBox(boss)).not.toBeNull();
  });

  it('swims after a hero out of its reach sooner than one beside it', () => {
    const waits = [30, 130].map((hero) => {
      const { game, boss } = itIsUp({ at: 'middle', hero });
      boss.pool.stood = 0;
      let ticks = 0;
      while (boss.move?.id !== 'deepGlide') {
        runTicks(game, 1);
        ticks++;
      }

      return ticks;
    });

    expect(waits[0]).toBeLessThan(60);
    expect(waits[1]).toBeGreaterThan(150);
  });

  it('goes once round, wide toward where it will land and close on the other side, before it leaps', () => {
    for (const [at, hero, heading] of [
      ['right', 60, -1],
      ['left', 180, 1],
    ]) {
      const { game, boss } = itIsUp({ at, hero });
      game.player.invincible = 9999;
      playMove(game, boss, 'leapCall', 62);
      const from = boss.x;
      const ways = [];
      while (boss.move?.id === 'leapCall') {
        ways.push((boss.x - from) * heading);
        runTicks(game, 1);
      }

      expect(Math.max(...ways), at).toBeGreaterThan(34);
      expect(Math.min(...ways), at).toBeLessThan(-8);
      expect(Math.min(...ways), at).toBeGreaterThan(-16);
      expect(ways.indexOf(Math.max(...ways)), at).toBeLessThan(ways.indexOf(Math.min(...ways)));
    }
  });

  it('has the water boil where it will break out, before it leaps', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    game.player.invincible = 9999;
    const { boils } = playMove(game, boss, 'leapCall', 60);
    const foam = () => game.summons.filter(({ sprite }) => sprite === 'falseNagaPlop');
    game.summons = [];
    runTicks(game, boils.from - boss.moveTime - 1);
    expect(foam()).toEqual([]);
    runTicks(game, boils.until - boils.from);

    expect(foam().length).toBeGreaterThan(1);
  });

  it('leaps from one pool into the other after the dark shape has gone round', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 130 });
    game.player.invincible = 9999;
    playMove(game, boss, 'leapCall', 1);

    const ways = [];
    const heights = [];
    let away = 0;
    let longest = 0;
    for (let i = 0; i < 260; i++) {
      runTicks(game, 1);
      away = hurtBox(boss) ? 0 : away + 1;
      longest = Math.max(longest, away);
      if (boss.move?.id === 'poolLeap') {
        heights.push(boss.y);
        ways.push(boss.x);
      }
    }

    expect(Math.min(...heights)).toBeLessThan(84);
    // the roots of the island's tree lie on the paving left of there
    expect(Math.min(...ways)).toBeGreaterThan(across(76));
    expect(heights.length).toBeGreaterThan(40);
    expect(boss.y).toBeGreaterThanOrEqual(136);
    expect(boss.pool).toMatchObject({ swim: null, leap: null });
    expect(longest).toBeLessThan(MOST_OUT_OF_REACH);
  });

  it.each(['left', 'right'])(
    'leaves one pool and goes into one pool, leaping from the %s along one bow that stands still',
    (at) => {
      const { game, boss } = itIsUp({ at, hero: 130 });
      game.player.invincible = 9999;
      playMove(game, boss, 'poolLeap', 1);

      const { from, to } = boss.pool.leap;
      const lowest = Math.max(waterAtIt(game, from), waterAtIt(game, to));
      const thrown = new Set();
      const seats = new Set();
      while (boss.pool.leap) {
        const { seat } = boss.pool.leap;
        const isBow = boss.moveTime > BOW.from && boss.moveTime <= BOW.until;
        seats.add(isBow ? `${seat.x} ${seat.y}` : `${seat.x} ${lowest}`);
        runTicks(game, 1);
        game.summons
          .filter(({ sprite }) => sprite === 'falseNagaSmack')
          .forEach(({ x }) => thrown.add(x));
      }

      expect([...seats]).toEqual([`${(from + to) / 2} ${lowest}`]);
      expect([...thrown].sort()).toEqual([from, to].map(Math.round).sort());
    },
  );

  it('passes over a hero who stands under the middle of its leap, and strikes one near its end', () => {
    const hurtAt = (hero) => {
      const { game, boss } = itIsUp({ at: 'right', hero });
      const { hp } = game.player;
      playMove(game, boss, 'leapCall', 210);

      return game.player.hp < hp;
    };

    expect([170, 175, 180].map(hurtAt)).toEqual([false, false, false]);
    expect(hurtAt(100)).toBe(true);
  });

  it('is up again soon when a blow stops it on its way up', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    playMove(game, boss, 'deepGlide', 80);
    Object.assign(boss, { state: 'idle', move: null });
    runTicks(game, 40);

    expect(boss.pool).toMatchObject({ swim: null, sunk: 0 });
    expect(hurtBox(boss)).not.toBeNull();
  });

  it('slips away to another place once it is beaten hard at one', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    boss.hp -= boss.maxHp * 0.2;
    runTicks(game, 2);

    expect(boss.move.id).toBe('deepGlide');
  });

  it('drifts back to its place when a blow has pushed it off it', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 130 });
    boss.x += 12;
    runTicks(game, 30);

    expect(boss.x).toBeCloseTo(PLACE.middle);
  });

  it('goes straight down where it stands, its hood shut first and heard', () => {
    const { game, boss, heard } = itIsUp({ at: 'right', hero: 60 });
    heard.length = 0;
    playMove(game, boss, 'deepGlide', ENTERS - 1);
    expect(heard).toContain('falseNagaShuts');
    expect(enemyAnimation(boss, ENEMY_SPRITES.falseNaga)).toEqual(['rise', 0]);
    expect(boss.pool.sunk).toBeLessThan(6);
    runTicks(game, GONE - ENTERS);

    expect([boss.x, boss.facing]).toEqual([PLACE.right, -1]);
    expect(boss.pool.sunk).toBeGreaterThan(88);
  });

  it('never leaves its two pools', { timeout: 20000 }, () => {
    const { game, boss } = itIsUp({ at: 'left', hero: 180 });
    for (let i = 0; i < 700; i++) {
      runTicks(game, 1);
      expect(boss.x).toBeGreaterThanOrEqual(across(20));
      expect(boss.x).toBeLessThanOrEqual(across(264));
    }
  });
});
