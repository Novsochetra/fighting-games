import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { AP_ARRIVAL, AP_END, AP_HIGHEST } from '../../../src/data/ap.js';
import { isYielding } from '../../../src/sim/bosses/yield.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { reactToHit } from '../../../src/sim/combat/hit-reaction.js';
import { COURT, apCourt } from '../../support/ap-court.js';
import { createApHero } from '../../support/ap-hero.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const COMES = 360;
const SECOND = 60;

let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(24);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function court(options) {
  const heard = [];
  const setting = apCourt({ io: { sfx: (key) => heard.push(key) }, ...options });
  ({ leave } = setting);

  return { ...setting, heard };
}

function metAp(options) {
  const setting = court(options);
  runTicks(setting.game, COMES);

  return { ...setting, boss: setting.game.boss };
}

describe('the Ap comes', () => {
  it('after a quiet while, unseen and out of reach, and only then with her name', () => {
    const { game, heard } = court();
    game.banner = null;
    runTicks(game, AP_ARRIVAL.hidden - 5);
    const { boss } = game;
    expect(hurtBox(boss)).toBeNull();
    expect(boss.shown).toBeUndefined();
    expect(game.banner).toBeNull();
    expect(heard).not.toContain('boom');

    runTicks(game, AP_ARRIVAL.card - AP_ARRIVAL.hidden + 10);
    expect(boss.shown).toBe(true);
    expect(game.banner.text).toBe('The Ap');
    expect(heard).toContain('apArrives');
    expect(heard).not.toContain('boom');
  });

  it('alone: she calls no raiders', () => {
    const { game } = metAp();
    game.player.invincible = 1e9;
    runTicks(game, 1300);
    expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
  });
});

describe('the Ap in the air', () => {
  // against a hero who runs about, so every way she moves is seen
  it('is never still for a second but where a hero has earned it', () => {
    const { game, zone, boss } = metAp();
    const hero = createApHero(game, zone, { strikes: false });

    let path = [];
    let least = Infinity;
    for (let i = 0; i < 60 * SECOND; i++) {
      hero();
      game.player.hp = 100;
      const before = { x: boss.x, y: boss.y };
      runTicks(game, 1);
      const counts = !boss.move?.exposed && hurtBox(boss) !== null && boss.hitstop === 0;
      path = counts ? [...path, Math.hypot(boss.x - before.x, boss.y - before.y)] : [];
      if (path.length === SECOND) {
        least = Math.min(
          least,
          path.reduce((sum, step) => sum + step, 0),
        );
        path.shift();
      }
    }

    expect(least).toBeGreaterThan(3);
  });

  it('keeps inside the court and off its floor', () => {
    const { game, zone, boss } = metAp();
    const hero = createApHero(game, zone);
    for (let i = 0; i < 40 * SECOND && boss.state !== 'ko'; i++) {
      hero();
      game.player.hp = 100;
      boss.hp = Math.max(boss.hp, 100);
      runTicks(game, 1);
      expect(boss.x).toBeGreaterThanOrEqual(zone.left + 20);
      expect(boss.x).toBeLessThanOrEqual(zone.right - 20);
      expect(boss.y).toBeLessThan(184 - 14);
    }
  });

  it('is thrown down by nothing: a heavy blow sends her swinging back, the next not at once', () => {
    const { game, boss } = metAp();
    const move = { launch: true, hitstun: 40, knockback: [3, -7] };
    const blow = { move, direction: 1, knockback: move.knockback, knockdown: true };
    reactToHit(game, boss, blow);
    expect(boss).toMatchObject({ state: 'hurt', airborne: false });

    boss.state = 'idle';
    reactToHit(game, boss, blow);
    expect(boss.state).toBe('idle');
  });

  it('feels half a blow in her hair and a whole one when she is low', () => {
    const { game, left, boss } = metAp({ court: { ...COURT, fences: [] } });
    const strike = (height) => {
      Object.assign(boss, { x: left + 200, y: 184 - height, hp: 594, state: 'idle', move: null });
      boss.ai.flight = { height, held: true };
      boss.ai.turn = { stage: 'rest', time: -999, next: 0, again: 0, ultReadyAt: 0, snags: 0 };
      Object.assign(game.player, { x: left + 182, facing: 1, state: 'idle', move: null });

      tap(game, 'light');
      for (let i = 0; i < 9; i++) {
        Object.assign(boss, { x: left + 200, y: 184 - height });
        runTicks(game, 1);
      }

      return 594 - boss.hp;
    };

    expect(strike(68)).toBe(3.5);
    runTicks(game, 30);
    expect(strike(40)).toBe(7);
  });
});

describe('the end of the Ap', () => {
  it('is quiet: she stops, her light goes to the way out, and her chest is left where she hung', () => {
    const { game, boss, heard } = metAp();
    game.effects = [];
    knockOut(game, boss, 1);
    game.slowMotion = 0;
    expect(boss).toMatchObject({ state: 'ko', airborne: false });
    expect(game.effects.filter(({ kind }) => kind === 'ring')).toEqual([]);
    expect(heard).not.toContain('ko');
    expect(game.banner.text).toBe('Her light goes home');

    const phases = [];
    let chestCame = null;
    for (let i = 0; i < 480 && boss.yielding.phase !== 'rest'; i++) {
      expect(isYielding(game)).toBe(true);
      phases.push(boss.yielding.phase);
      runTicks(game, 1);
      chestCame ??= game.chests.length ? phases.length : null;
    }

    expect([...new Set(phases)]).toEqual(['bow', 'shrink', 'drift']);
    expect(chestCame).toBe(phases.indexOf('drift'));
    expect(isYielding(game)).toBe(false);
    expect(game.lootTime).toBeGreaterThan(0);
    expect(heard).toContain('apLamp');
  });

  it('comes to the lamp over the gate where the road has one', () => {
    const { game, zone, boss } = metAp({ court: { ...COURT, gateLamp: [330, 60] } });
    knockOut(game, boss, 1);
    game.slowMotion = 0;
    runTicks(game, 480);
    expect(boss.yielding.phase).toBe('rest');
    expect(boss.x).toBeCloseTo(zone.left + 330, 1);
    expect(boss.y).toBeCloseTo(184 - 60, 1);
  });

  it('is seen: she sinks clear of the words over the court while her face is still large', () => {
    const { game, boss } = metAp();
    boss.y = AP_HIGHEST;
    knockOut(game, boss, 1);
    game.slowMotion = 0;
    runTicks(game, AP_END.still - 1);
    expect(boss.yielding.phase).toBe('bow');
    expect(boss.y).toBeGreaterThan(AP_END.under - 6);
  });

  // over the ledge of the gate her hair was cut off to the last of her bow
  it('comes up again at the end of her bow where a ledge is under her', () => {
    const { ground } = COURT;
    const ledge = { ...COURT, ground: [...ground.slice(0, 3), [270, 0], [270, 32], [384, 32]] };
    const { game, zone, boss } = metAp({ court: ledge });
    Object.assign(boss, { x: zone.left + 330, y: 100 });
    knockOut(game, boss, 1);
    game.slowMotion = 0;
    const ys = [];
    for (let time = 0; time < AP_END.still - 1; time++) {
      runTicks(game, 1);
      ys.push(boss.y);
    }

    expect(Math.max(...ys) - boss.y).toBeGreaterThanOrEqual(16);
    expect(184 - 32 - boss.y).toBeGreaterThan(44);
  });

  it('is the same from out of a swoop', () => {
    const { game, boss } = metAp();
    startMove(game, boss, 'apSwoop');
    runTicks(game, 48);
    const at = boss.x;
    knockOut(game, boss, 1);
    game.slowMotion = 0;
    runTicks(game, 30);
    expect(boss.x).toBeCloseTo(at, 5);
  });
});
