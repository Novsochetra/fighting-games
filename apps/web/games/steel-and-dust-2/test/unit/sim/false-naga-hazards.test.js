import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { FALSE_NAGA_POINTS } from '../../../src/data/enemies/false-naga-sheet.js';
import { SHOT_FLIES } from '../../../src/sim/hazards/false-naga-shots.js';
import { waterOverIt } from '../../../src/sim/bosses/false-naga-places.js';
import { DRONE_TELL } from '../../../src/sim/hazards/false-naga-drones.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { runTicks } from '../../support/test-game.js';
import { across, playMove, itIsUp, shotsOf } from '../../support/false-naga-game.js';

const { droneCall, droneCalls, bladeTail, hotShots } = ENEMY_MOVES;

function hurtIn(ticks, { game, boss }, move) {
  const { hp } = game.player;
  playMove(game, boss, move, ticks);

  return game.player.hp < hp;
}

describe('the wave of its tail', () => {
  it('rolls the length of the paving from the kerb, and both ways from the middle', () => {
    const sent = ['right', 'middle'].map((at) => {
      const { game, boss } = itIsUp({ at, hero: 60 });
      playMove(game, boss, 'bladeTail', bladeTail.slaps + 2);

      return shotsOf(game, 'falseNagaWave').map(({ direction }) => direction);
    });

    expect(sent).toEqual([[-1], [-1, 1]]);
  });

  it('starts from under its blades, where it lies on the longer end of the paving', () => {
    for (const [at, hero, facing] of [
      ['left', 20, 1],
      ['middle', 190, -1],
      ['right', 60, -1],
    ]) {
      const { game, boss } = itIsUp({ at, hero });
      playMove(game, boss, 'bladeTail', bladeTail.slaps + 1);

      expect(boss.facing, at).toBe(facing);
      for (const { x } of shotsOf(game, 'falseNagaWave')) {
        expect(Math.abs(x - (boss.x + facing * FALSE_NAGA_POINTS.blades.ahead)), at).toBeLessThan(
          20,
        );
      }
    }
  });

  it('runs out at the end of the paving', () => {
    const { game, boss } = itIsUp({ at: 'left', hero: 130 });
    game.player.invincible = 9999;
    playMove(game, boss, 'bladeTail', bladeTail.slaps + 2);
    const wave = shotsOf(game, 'falseNagaWave').find(({ direction }) => direction > 0);
    runTicks(game, 90);

    expect(wave.x).toBeGreaterThan(across(180));
    expect(wave.x).toBeLessThan(across(200));
    expect(shotsOf(game, 'falseNagaWave')).toEqual([]);
  });

  it('strikes a hero on the stones and rolls under one on a slab', () => {
    const onStones = itIsUp({ at: 'right', hero: 60 });
    const onSlab = itIsUp({ at: 'right', hero: 16 });
    onSlab.game.player.y = 120;

    expect(hurtIn(170, onStones, 'bladeTail')).toBe(true);
    expect(hurtIn(170, onSlab, 'bladeTail')).toBe(false);
  });

  it('throws up water and dust where its blades strike the stones, and no cloud over the hero', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'bladeTail', bladeTail.slaps + 1);
    const [smack] = game.summons.filter(({ sprite }) => sprite === 'falseNagaSmack');
    const dust = game.particles.filter(({ kind }) => kind === 'dust');

    expect(Math.abs(smack.x - boss.x)).toBeGreaterThan(40);
    expect(dust.some(({ x }) => Math.abs(x - smack.x) < 8)).toBe(true);
    expect(game.summons.some(({ sprite }) => sprite === 'falseNagaSteam')).toBe(false);
  });

  it('is followed by its neck on the kerb, when every blow counts double', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'bladeTail', 110);

    expect(boss.move.id).toBe('overheats');
    expect(boss.move.exposed).toBe(true);
  });
});

const STONES = [
  [8, 200],
  [240, 384],
];
const isOnStones = (x) =>
  STONES.some(([left, right]) => x >= across(left + 12) && x <= across(right - 12));

describe('the three hot shots', () => {
  const landed = hotShots.bolts.at + SHOT_FLIES;

  it('mark their spots long before they land, with room to stand between', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    playMove(game, boss, 'hotShots', hotShots.bolts.marksAt + 2);
    const spots = shotsOf(game, 'falseNagaShot').map(({ x }) => x);

    expect(spots).toHaveLength(3);
    const [first, second, third] = [...spots].sort((one, other) => one - other);
    expect(Math.min(second - first, third - second)).toBeGreaterThan(26 + 16);
    expect(landed - hotShots.bolts.marksAt).toBeGreaterThan(50);
  });

  it.each(['left', 'middle', 'right'])('are always three, on the stones, from the %s', (at) => {
    for (const hero of [12, 60, 130, 196, 256, 330]) {
      const { game, boss } = itIsUp({ at, hero });
      playMove(game, boss, 'hotShots', hotShots.bolts.marksAt + 2);
      const spots = shotsOf(game, 'falseNagaShot').map(({ x }) => x);

      expect(spots, `hero at ${hero}`).toHaveLength(3);
      for (const x of spots) {
        expect(isOnStones(x)).toBe(true);
        expect((x - boss.x) * boss.facing, `${x}, before it`).toBeGreaterThan(14);
      }
    }
  });

  it('strike a hero who stays on a spot and spare one who steps between two', () => {
    const stays = itIsUp({ at: 'right', hero: 100 });
    const steps = itIsUp({ at: 'right', hero: 100 });
    playMove(steps.game, steps.boss, 'hotShots', hotShots.bolts.marksAt + 2);
    const { hp } = steps.game.player;
    steps.game.player.x += 24;
    runTicks(steps.game, 100);

    expect(hurtIn(120, stays, 'hotShots')).toBe(true);
    expect(steps.game.player.hp).toBe(hp);
  });

  it('leave its jaws one after another, each heard with a cough of steam', () => {
    const { game, boss, heard } = itIsUp({ at: 'right', hero: 60 });
    const { at, every, count } = hotShots.bolts;
    game.player.invincible = 9999;
    heard.length = 0;
    playMove(game, boss, 'hotShots', at - 1);
    expect(heard).toContain('falseNagaHeats');
    expect(heard).not.toContain('falseNagaSpits');

    for (let shot = 0; shot < count; shot++) {
      runTicks(game, shot ? every : 2);
      const steam = game.summons.findLast(({ sprite }) => sprite === 'falseNagaSteam');

      expect(heard.filter((key) => key === 'falseNagaSpits')).toHaveLength(shot + 1);
      expect(steam.x).toBeCloseTo(boss.x + boss.facing * FALSE_NAGA_POINTS.spits.ahead);
      expect(enemyAnimation(boss, ENEMY_SPRITES.falseNaga)).toEqual(['bolts', 4]);
    }
  });
});

describe('its drones', () => {
  it('ring the water first, then strike a hero in their way once', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    const { hp, maxHp } = game.player;
    playMove(game, boss, 'droneCall', 10 + DRONE_TELL - 2);

    expect(shotsOf(game, 'falseNagaDrone')).toHaveLength(2);
    expect(game.player.hp).toBe(hp);
    runTicks(game, 160);
    expect(hp - game.player.hp).toBeGreaterThan(0);
    expect(hp - game.player.hp).toBeLessThan(maxHp * 0.16);
  });

  it('come from both ends once it has turned, the second string when the first is in the water', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'droneCalls', droneCalls.drones.at + 2);
    const leaders = shotsOf(game, 'falseNagaDrone').filter(({ leads }) => leads);

    expect(leaders.map(({ direction }) => direction).sort()).toEqual([-1, 1]);
    const [first] = leaders;
    const { since, ticks } = first.hops.at(-1);
    const strays = shotsOf(game, 'falseNagaDrone').find(({ leads }) => !leads);
    const isIn = since + ticks + (first.time - strays.time);

    expect(first.time - leaders[1].time).toBeGreaterThan(isIn);
    expect(first.time - leaders[1].time).toBeLessThan(isIn + 24);
  });

  it('cross before it once each, and not where they come up or go down', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    game.player.invincible = 9999;
    playMove(game, boss, 'droneCall', droneCall.drones.at + 1);
    const [leader] = shotsOf(game, 'falseNagaDrone');
    const crossed = [];
    while (!leader.dead) {
      runTicks(game, 1);
      crossed.push(Boolean(leader.crosses));
    }

    const [first, last] = [crossed.indexOf(true), crossed.lastIndexOf(true)];
    expect(first).toBeGreaterThan(DRONE_TELL);
    expect(crossed.slice(first, last).every(Boolean)).toBe(true);
    expect(last).toBeLessThan(crossed.length - 20);
  });

  it('come from the end it turns to', () => {
    for (const hero of [40, 180]) {
      const { game, boss } = itIsUp({ at: 'middle', hero });
      playMove(game, boss, 'droneCall', 14);
      const [leader] = shotsOf(game, 'falseNagaDrone').filter(({ leads }) => leads);

      expect(leader.direction).toBe(-boss.facing);
    }
  });

  function wayFrom(place, hero) {
    const { game, boss } = itIsUp({ at: place, hero });
    game.player.invincible = 9999;
    playMove(game, boss, 'droneCall', droneCall.drones.at + 1);
    const [leader] = shotsOf(game, 'falseNagaDrone').filter(({ leads }) => leads);
    const way = [];
    for (let i = 0; i < 260 && !leader.dead; i++) {
      runTicks(game, 1);
      if (leader.time > 0) {
        way.push({ x: leader.x, y: leader.y });
      }
    }

    return { game, boss, leader, way };
  }

  it.each([
    ['right', 60],
    ['middle', 60],
    ['middle', 180],
  ])('come up out of the water where they ringed it, called from the %s', (place, hero) => {
    const { game, leader, way } = wayFrom(place, hero);

    const { from } = leader.hops[0];
    expect(Math.abs(way[0].x - from.x)).toBeLessThan(3);
    expect(way[0].y).toBeGreaterThan(waterOverIt(game, from.x));
  });

  const CHIN = 44;

  it.each([
    ['right', 60],
    ['middle', 60],
    ['middle', 180],
    ['left', 180],
  ])('never go across its head, called from the %s (hero %i)', (place, hero) => {
    const { boss, way } = wayFrom(place, hero);
    const past = way.filter(({ x }) => Math.abs(x - boss.x) < 16);

    expect(past.length).toBeGreaterThan(4);
    expect(Math.min(...past.map(({ y }) => y))).toBeGreaterThan(boss.y - CHIN);
  });

  it('strike sparks off the stones as they skim them, with a scrape of metal', () => {
    const { game, boss, heard } = itIsUp({ at: 'right', hero: 60 });
    game.player.invincible = 9999;
    playMove(game, boss, 'droneCall', droneCall.drones.at + DRONE_TELL);
    game.particles.length = 0;
    const scrapes = () => heard.filter((key) => key === 'falseNagaPlate').length;
    const before = scrapes();
    for (let i = 0; i < 160 && scrapes() === before; i++) {
      runTicks(game, 1);
    }

    expect(scrapes()).toBe(before + 1);
    expect(game.particles.length).toBeGreaterThan(4);
  });

  it('come down on the slab at the end of the paving, never through it', () => {
    const { way } = wayFrom('right', 60);
    const over = way.filter(({ x }) => x > across(173) && x < across(199));

    expect(Math.max(...over.map(({ y }) => y))).toBeLessThanOrEqual(120);
  });
});
