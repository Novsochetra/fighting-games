import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOSS_ULT_SHARE } from '../../../src/data/boss-toughness.js';
import { lionsOf } from '../../../src/sim/bosses/pair-state.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { freezeTarget } from '../../../src/sim/combat/freeze.js';
import { releaseFirefly } from '../../../src/sim/summons/fireflies.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { reviveHero } from '../../../src/sim/stage/revive.js';
import { igniteTarget } from '../../../src/sim/summons/burn.js';
import { WAKES_AFTER, arriveOnTerrace, setDown, standOff } from '../../support/lion-terrace.js';
import { seededRandom } from '../../support/seeded-random.js';
import { fireUltimate } from '../../support/boss-ult.js';
import { press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LIGHT = { damage: 5, knockback: [1, 0], hitstop: 0, hitstun: 10 };
const ULTIMATE = { damage: 40, knockback: [2, -4], launch: true, hitstop: 0, ultimate: true };

const strike = (game, target, move) =>
  applyHit(game, { attacker: game.player, target, move, x: target.x, y: target.y - 20 });

beforeEach(() => {
  Math.random = seededRandom(5);
});
afterEach(() => {
  Math.random = originalRandom;
});

describe('two lions with one health', () => {
  it('lose from the one bar whichever of them is struck', () => {
    const scene = standOff();
    const { game, lead, twin } = scene;
    for (const lion of lionsOf(scene)) {
      const before = lead.hp;
      strike(game, lion, LIGHT);

      expect(lead.hp).toBe(before - LIGHT.damage);
      expect(twin.hp).toBe(lead.hp);
    }

    expect(twin.maxHp).toBe(lead.maxHp);
    expect(game.boss).toBe(lead);
  });

  it('take from an ultimate that finds them both what one boss would', () => {
    const scene = standOff();
    const { game, lead } = scene;
    const before = lead.hp;
    lionsOf(scene).forEach((lion) => strike(game, lion, ULTIMATE));

    expect(before - lead.hp).toBeCloseTo(ULTIMATE.damage * BOSS_ULT_SHARE);
  });

  it('take the same from it while one of them is stone', () => {
    const { game, lead, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    const before = lead.hp;
    strike(game, lead, ULTIMATE);
    strike(game, twin, ULTIMATE);

    expect(before - lead.hp).toBeCloseTo(ULTIMATE.damage * BOSS_ULT_SHARE);
  });
});

// what one ultimate takes from the bar, with both lions up, one of them stone, or one there alone
function ultimateTakes(hero, { stone = false, alone = false, twinAt = 260 } = {}) {
  Math.random = seededRandom(5);
  const share = stone ? 0.9 : 0.48;
  const { game, lead, twin } = standOff({ hero, share, leadAt: 130, twinAt, heroAt: 195 });
  if (stone) {
    startMove(game, twin, 'lionAsleep');
  }

  if (alone) {
    game.fighters = game.fighters.filter((fighter) => fighter !== twin);
    lead.twin = null;
    lead.ai.pair = null;
  }

  const before = lead.hp;
  fireUltimate(game);

  return before - lead.hp;
}

describe('an ultimate that goes from raider to raider', () => {
  it.each(['blue', 'bokator', 'angkor', 'redstorm'])(
    'takes from the pair what it would from one (%s)',
    (hero) => {
      const one = ultimateTakes(hero, { alone: true });

      expect(one).toBeGreaterThan(20);
      expect(ultimateTakes(hero) / one).toBeCloseTo(1, 1);
      expect(ultimateTakes(hero, { stone: true }) / one).toBeCloseTo(1, 1);
    },
  );

  it('takes no more from a pair so close that one blow reaches both', () => {
    const one = ultimateTakes('redstorm', { alone: true });

    expect(ultimateTakes('redstorm', { twinAt: 160 }) / one).toBeCloseTo(1, 1);
  });
});

describe('a lion that is stone', () => {
  it('takes nothing from any blow, an ultimate least of all, and does not stir', () => {
    const { game, lead, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    const before = { hp: lead.hp, x: twin.x, score: game.score, meter: game.ultMeter };
    for (const move of [LIGHT, { ...LIGHT, damage: 30, launch: true }, ULTIMATE]) {
      expect(strike(game, twin, move)).toBe(true);
    }

    expect({ hp: lead.hp, x: twin.x, score: game.score, meter: game.ultMeter }).toEqual(before);
    expect(twin.move.id).toBe('lionAsleep');
    expect(game.floaters.some((floater) => floater.text === 'stone')).toBe(true);
  });

  // the hero between the two, the stone one the nearer
  function besideTheStone() {
    const scene = arriveOnTerrace();
    const { game, lead, twin } = scene;
    runTicks(game, WAKES_AFTER + 80);
    setDown(game, lead, twin.x + 94);
    lead.ai.cooldown = Infinity;
    setDown(game, game.player, twin.x + 30);

    return scene;
  }

  it('never turns the hero from the one that is awake', () => {
    const { game } = besideTheStone();
    game.player.facing = 1;
    press(game, 'light');
    runTicks(game, 4);

    expect(game.player.state).toBe('attack');
    expect(game.player.facing).toBe(1);
  });

  it('draws no firefly off the one that is awake', () => {
    const { game, lead } = besideTheStone();
    const before = lead.hp;
    const { x, y } = game.player;
    const flight = { x, y: y - 26, angle: 0, hit: { ...LIGHT, damage: 3 }, stings: 2, life: 120 };
    releaseFirefly(game, flight);
    runTicks(game, 100);

    expect(before - lead.hp).toBe(6);
  });

  it('leaves alone a blow that also reaches the one fighting in front of it', () => {
    const { game, lead, twin } = besideTheStone();
    setDown(game, lead, twin.x + 10);
    setDown(game, game.player, twin.x - 34);
    game.player.facing = 1;
    const before = lead.hp;
    press(game, 'light');
    runTicks(game, 14);

    expect(lead.hp).toBeLessThan(before);
    expect(twin.blockFlash).toBe(0);
    expect(game.floaters.map(({ text }) => text)).not.toContain('stone');
  });

  it('is not held by ice either', () => {
    const { game, twin } = arriveOnTerrace();
    freezeTarget(game, twin, { duration: 200 });

    expect(Boolean(twin.frozen)).toBe(false);
    expect(game.summons).toEqual([]);
  });

  it('is walked past, not into', () => {
    const { game, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    setDown(game, game.player, twin.x - 4);
    runTicks(game, 10);

    expect(Math.abs(game.player.x - (twin.x - 4))).toBeLessThan(1);
  });

  it('puts out what still burned it as the grey closes', () => {
    const { game, lead, twin } = standOff({ share: 0.9 });
    igniteTarget(game, twin, 2000);
    lead.ai.pair.tired = twin;
    for (let i = 0; i < 200 && twin.move?.id !== 'lionStone'; i++) {
      runTicks(game, 1);
    }

    runTicks(game, 30);
    const before = lead.hp;
    runTicks(game, 60);

    expect(lead.hp).toBe(before);
    expect(game.summons.filter((summon) => summon.kind === 'burn')).toEqual([]);
  });

  it('is not thrown off its plinth as a fallen hero gets up beside it', () => {
    const { game, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    setDown(game, game.player, twin.x - 20);
    reviveHero(game, game.player);

    expect(twin.move.id).toBe('lionAsleep');
  });
});

describe('the last blow', () => {
  it('on either lion ends the fight once: one chest, one reward, and the loot time', () => {
    for (const struck of ['lead', 'twin']) {
      const scene = standOff();
      const { game, lead } = scene;
      lead.hp = 1;
      const { score } = game;
      strike(game, scene[struck], LIGHT);

      expect(game.lootTime, struck).toBe(1);
      expect(game.chests, struck).toHaveLength(1);
      expect(game.score - score, struck).toBeGreaterThanOrEqual(5000);
      expect(game.score - score, struck).toBeLessThan(5200);
      expect(game.banner.text, struck).toBe('The lions rest');
      expect(lionsOf(scene).map(hurtBox), struck).toEqual([null, null]);
    }
  });

  it('breaks neither: both walk home, climb their plinths and are stone again, whole', () => {
    const scene = standOff();
    const { game, lead, twin, zone } = scene;
    lead.hp = 1;
    strike(game, twin, LIGHT);
    runTicks(game, 700);

    expect(game.fighters).toEqual(expect.arrayContaining([lead, twin]));
    expect(lionsOf(scene).map((lion) => lion.resting.step)).toEqual(['sit', 'sit']);
    expect(lionsOf(scene).map((lion) => Math.round(lion.x))).toEqual(zone.pair.plinths);
    expect(lionsOf(scene).map((lion) => lion.facing)).toEqual(zone.pair.faces);
    expect(lionsOf(scene).some((lion) => lion.removed)).toBe(false);
  });

  it('on a lion up on the lintel brings it down on its feet first', () => {
    const { game, lead, twin } = standOff();
    Object.assign(twin, { y: twin.y - 72, airborne: true });
    lead.hp = 1;
    strike(game, twin, LIGHT);
    runTicks(game, 400);

    expect(twin.resting.step).toBe('sit');
    expect(twin.y).toBeGreaterThan(lead.y - 1);
  });
});
