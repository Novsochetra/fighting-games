import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { callStorm } from '../../../src/sim/bosses/storm-front.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { COURT_LEFT, closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const SCREEN = 384;
let court = null;

function playMove(arena, id, options) {
  startMove(arena.game, arena.krut, id);

  return playWhile(arena, () => arena.krut.move, options);
}

const riseOf = (krut) => GROUND_Y - krut.y;
const shotsOf = (game, kind) => game.projectiles.filter((shot) => shot.kind === kind);

describe('Krut in a fight', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('swoops the whole floor behind his own shadow, and knocks down who stands in it', () => {
    const arena = krutArena({ court });
    const { game, krut } = arena;
    const shadowThere = [];
    const krutThere = [];
    playMove(arena, 'krutSwoop', {
      watch: (tick) => {
        const [shadow] = shotsOf(game, 'krutShadow');
        if (shadow && Math.abs(shadow.x - 420) < 12) {
          shadowThere.push(tick);
        }

        if (krut.moveTime > krut.move?.startup && Math.abs(krut.x - 420) < 20) {
          krutThere.push(tick);
        }
      },
    });

    expect(krutThere[0] - shadowThere[0]).toBeGreaterThanOrEqual(30);
    expect(game.player.hp).toBeLessThan(game.player.maxHp);
  });

  it('passes under a hero who jumps him', () => {
    const arena = krutArena({ court });
    const { game, krut } = arena;
    playMove(arena, 'krutSwoop', {
      watch: () => {
        if (krut.moveTime >= 62 && krut.x - game.player.x < 96 && !game.player.airborne) {
          game.input.pressed.jump = true;
        }
      },
    });

    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('lifts over a stone with a hero behind it, and strikes one in front of it', () => {
    // the stone stands from 60 to 116 in the court, and he comes from the right
    const behind = krutArena({ court, hero: 44, at: 300 });
    let highest = 0;
    playMove(behind, 'krutSwoop', {
      watch: () => {
        if (behind.krut.moveTime > 62 && behind.krut.moveTime < 116) {
          highest = Math.max(highest, riseOf(behind.krut));
        }
      },
    });
    expect(behind.game.player.hp).toBe(behind.game.player.maxHp);
    expect(highest).toBeGreaterThan(36);

    const before = krutArena({ court, hero: 136, at: 300 });
    playMove(before, 'krutSwoop');
    expect(before.game.player.hp).toBeLessThan(before.game.player.maxHp);
  });

  it('has sand and chips split on the far face of the stone that saves the hero', () => {
    const arena = krutArena({ court, hero: 44, at: 300 });
    const { game } = arena;
    const flakes = [];
    playMove(arena, 'krutSwoop', {
      watch: () => {
        const fresh = game.particles.filter(({ kind, life }) => kind === 'chunk' && life === 33);
        flakes.push(...fresh.map(({ x }) => x));
      },
    });

    // the stone's face to him is at 116 in the court
    expect(flakes.length).toBeGreaterThan(3);
    expect(flakes.every((x) => Math.abs(x - COURT_LEFT - 116) < 8)).toBe(true);
  });

  it('tells the player of the stones at his first storm', () => {
    const { game, krut } = krutArena({ court, hero: 200, at: 300 });
    game.hintsSeen = {};
    runTicks(game, 5);
    expect(game.hint?.id).not.toBe('shelter');

    game.hint = null;
    callStorm(game, krut, { storm: { ticks: 200 } });
    runTicks(game, 5);
    expect(game.hint.id).toBe('shelter');
  });

  it('blows a gale away from him, with two dust devils in it, and lets it go when he is brought down', () => {
    const arena = krutArena({ court, hero: 200, at: 300 });
    const { game, krut } = arena;
    game.player.x = 470;
    startMove(game, krut, 'krutRear');
    playWhile(arena, () => krut.move?.id === 'krutRear');
    runTicks(game, 6);
    expect(shotsOf(game, 'dustDevil')).toHaveLength(2);
    game.projectiles = [];
    const { x } = game.player;
    runTicks(game, 40);
    expect(game.player.x).toBeLessThan(x - 15);

    startMove(game, krut, 'krutKneel');
    runTicks(game, 2);
    expect(game.gale).toBeNull();
  });

  it('throws three feathers that stand in the paving and stop a walker, but not a dash', () => {
    const arena = krutArena({ court });
    const { game } = arena;
    game.player.invincible = 9999;
    playMove(arena, 'krutFeathers');
    playWhile(arena, () => shotsOf(game, 'krutFeather').length > 0);
    const [feather] = shotsOf(game, 'krutFeatherStuck');
    expect(shotsOf(game, 'krutFeatherStuck')).toHaveLength(3);

    game.player.x = feather.x - 14;
    game.input.held.right = true;
    runTicks(game, 40);
    expect(game.player.x).toBeLessThan(feather.x);
    game.input.pressed.dash = true;
    runTicks(game, 12);
    expect(game.player.x).toBeGreaterThan(feather.x);
  });

  it('climbs out of sight and drops where his shadow lay still for half a second', () => {
    const arena = krutArena({ court });
    const { game, krut } = arena;
    game.player.invincible = 9999;
    startMove(game, krut, 'krutRise');
    playWhile(arena, () => krut.move?.id === 'krutRise');
    runTicks(game, 47);
    const [shadow] = shotsOf(game, 'krutShadow');
    const spot = shadow.x;
    expect(krut.y).toBeLessThan(0);
    expect(hurtBox(krut)).toBeNull();
    game.player.x += 90;

    const waited = playWhile(arena, () => krut.move?.id === 'krutStoop');
    expect(waited).toBeGreaterThanOrEqual(30);
    runTicks(game, 2);
    expect([Math.abs(krut.x - spot) < 2, krut.y]).toEqual([true, GROUND_Y]);
  });

  it("comes down clear of the screen's right side, where a phone's buttons lie", () => {
    const arena = krutArena({ court, hero: 370 });
    const { game, krut, left } = arena;
    game.player.invincible = 9999;
    startMove(game, krut, 'krutStoop');
    playWhile(arena, () => krut.move?.id === 'krutStoop');

    expect(krut.move.id).toBe('krutLand');
    expect(krut.x).toBeLessThanOrEqual(left + 384 - 110);
    expect(krut.x).toBeGreaterThan(left + 240);
  });

  it('lies open after the stoop: a blow on him tells twice and does not stir him', () => {
    const arena = krutArena({ court });
    const { game, krut } = arena;
    startMove(game, krut, 'krutLand');
    runTicks(game, 30);
    Object.assign(game.player, { x: krut.x - 24, facing: 1, state: 'idle', y: GROUND_Y });
    Object.assign(game.player, { airborne: false, vx: 0, vy: 0, hitstop: 0 });
    game.input.pressed.light = true;
    const { hp } = krut;
    runTicks(game, 20);
    expect(hp - krut.hp).toBeGreaterThanOrEqual(8);
    expect(krut.move.id).toBe('krutLand');
  });

  it('goes into the storm and comes out of it twice, his eyes lit first, and ends in sight', () => {
    const arena = krutArena({ court });
    const { game, krut, left } = arena;
    game.player.invincible = 9999;
    const seen = [];
    let kindled = null;
    playMove(arena, 'krutIntoStorm', {
      watch: (tick) => {
        if (game.stormEyes && game.stormEyes !== kindled?.eyes) {
          kindled = { eyes: game.stormEyes, tick };
        }

        const inside = krut.x > left && krut.x < left + SCREEN;
        const came = krut.move?.pass && inside && seen.at(-1)?.eyes !== kindled.eyes;
        if (came) {
          seen.push({ eyes: kindled.eyes, waited: tick - kindled.tick, side: krut.facing });
        }
      },
    });

    expect(seen).toHaveLength(2);
    for (const { eyes, waited, side } of seen) {
      expect(waited).toBeGreaterThanOrEqual(30);
      expect(Math.sign(left + SCREEN / 2 - eyes.x)).toBe(side);
    }

    expect(krut.x).toBeGreaterThan(left);
    expect(krut.x).toBeLessThan(left + SCREEN);
  });

  it('rains feathers in ranks with room to stand, never off the screen, and lies spent after', () => {
    const arena = krutArena({ court });
    const { game, krut, left } = arena;
    const seen = new Set();
    playMove(arena, 'krutTempest', {
      watch: () => {
        seen.add(krut.move?.id);
        const marks = shotsOf(game, 'krutRain');
        if (marks.length) {
          const nearest = marks.reduce((best, mark) =>
            Math.abs(mark.x - game.player.x) < Math.abs(best.x - game.player.x) ? mark : best,
          );
          game.player.x = nearest.x + 24;
        }

        expect(krut.x).toBeGreaterThan(left);
        expect(krut.x).toBeLessThan(left + SCREEN);
      },
    });

    expect(game.player.hp).toBe(game.player.maxHp);
    expect([...seen]).toEqual(['krutTempest', 'krutRain', 'krutSink', 'krutSpent', undefined]);
  });

  it.each(['krutArrive', 'krutSwoop', 'krutRear', 'krutPerch', 'krutLowPerch', 'krutIntoStorm'])(
    'plays %s through on a road with no perch, niche or stone of his',
    (id) => {
      const arena = krutArena();
      expect(playMove(arena, id)).toBeLessThan(900);
      expect(Number.isFinite(arena.krut.x + arena.krut.y)).toBe(true);
    },
  );
});
