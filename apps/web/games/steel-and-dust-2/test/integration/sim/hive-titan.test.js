import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  BREATH,
  CLAP,
  DRIFT,
  PALM,
  RINGS,
  STUN,
  SWEEP,
} from '../../../src/data/enemies/hive-titan-beats.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { duelWithHiveTitan, meetHiveTitan, sanctuary } from '../../support/hive-titan-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const at = (offset) => sanctuary.left + offset;
const MIDDLE = 196;
const [LEFT_GONG] = sanctuary.faceHome.gongs;

function healthLostTo(game, move, { ticks, steer = () => {} }) {
  const { player, boss } = game;
  player.hp = player.maxHp;
  startMove(game, boss, move);
  for (let i = 0; i < ticks; i++) {
    steer(i, boss.duel);
    runTicks(game, 1);
  }

  ['left', 'right', 'jump'].forEach((action) => release(game, action));

  return player.maxHp - player.hp;
}

function heroAt(game, offset) {
  runTicks(game, 1);
  stand(game, game.player, at(offset));
  Object.assign(game.player, { hitstun: 0, invincible: 0, facing: 1 });
}

describe('Hive Titan', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('comes down out of the sky, and is announced as he roars', () => {
    const game = meetHiveTitan();
    const { boss } = game;
    runTicks(game, 10);
    expect(boss.move.id).toBe('hiveTitanRise');
    expect(boss.duel.face.x).toBe(boss.duel.home.x);
    expect(boss.duel.face.y).toBeLessThan(-40);
    expect(hurtBox(boss)).toBeNull();
    expect(game.banner?.text).not.toBe('Hive Titan');
    runTicks(game, 150);
    expect(game.banner).toMatchObject({ text: 'Hive Titan', place: boss.def.namePlace });
    expect(boss.duel.face.y).toBeCloseTo(boss.duel.home.y, -1);
    expect(hurtBox(boss)).not.toBeNull();
  });

  it('brings his palm down where the hero stood, and it lies open for a while', () => {
    const game = duelWithHiveTitan();
    heroAt(game, 150);
    expect(healthLostTo(game, 'hiveTitanPalm', { ticks: PALM.over })).toBeGreaterThan(0);
    runTicks(game, 2);
    expect(game.boss.move.id).toBe('hiveTitanLie');
    expect(game.boss.move.exposed).toBe(true);
    const [open] = game.boss.duel.struck;
    expect(open.pose).toBe('palmLit');
    expect(open.y).toBe(game.boss.duel.floor);
  });

  it('misses with his palm a hero who walks out of its shadow and jumps the wave', () => {
    const game = duelWithHiveTitan();
    heroAt(game, 150);
    const steer = (i) => {
      if (i === PALM.lock) {
        press(game, 'right');
      }

      if (i === PALM.land) {
        release(game, 'right');
      }

      if (game.projectiles.some(({ x }) => Math.abs(x - game.player.x) < 30)) {
        press(game, 'jump');
      }
    };
    expect(healthLostTo(game, 'hiveTitanPalm', { ticks: PALM.over + 20, steer })).toBe(0);
  });

  it('brings a second palm down beside the first, never on it', () => {
    const game = duelWithHiveTitan();
    heroAt(game, 150);
    healthLostTo(game, 'hiveTitanTwoPalms', {
      ticks: 200,
      steer: () => stand(game, game.player, at(150)),
    });
    const [first, second] = game.boss.duel.struck;
    expect(Math.abs(first.x - second.x)).toBeGreaterThanOrEqual(44);
  });

  it('sweeps the whole floor, but not over who jumps', () => {
    const game = duelWithHiveTitan();
    heroAt(game, MIDDLE);
    expect(healthLostTo(game, 'hiveTitanSweep', { ticks: SWEEP.over })).toBeGreaterThan(0);
    runTicks(game, 200);
    heroAt(game, MIDDLE);
    const { player } = game;
    const steer = (_i, { acts }) => {
      const [{ hand, age }] = acts;
      if (hand && age > SWEEP.rush && Math.abs(hand.x - player.x) < 90 && !player.airborne) {
        press(game, 'jump');
      }
    };
    expect(healthLostTo(game, 'hiveTitanSweep', { ticks: SWEEP.over - 1, steer })).toBe(0);
  });

  it("sweeps by under a hero on a gong's plinth", () => {
    const game = duelWithHiveTitan();
    heroAt(game, LEFT_GONG - sanctuary.left);
    Object.assign(game.player, { y: game.boss.duel.floor - 16 });
    expect(healthLostTo(game, 'hiveTitanSweep', { ticks: SWEEP.over })).toBe(0);
  });

  it('claps on who stays between his hands', () => {
    const game = duelWithHiveTitan();
    heroAt(game, MIDDLE);
    expect(healthLostTo(game, 'hiveTitanClap', { ticks: CLAP.over })).toBeGreaterThan(0);
  });

  it('pulls a hero who stands into his mouth and bites, and lets go who runs', () => {
    const game = duelWithHiveTitan();
    heroAt(game, MIDDLE - 90);
    const bitten = healthLostTo(game, 'hiveTitanBreath', { ticks: BREATH.over });
    expect(bitten).toBeGreaterThan(0);
    runTicks(game, 200);
    heroAt(game, MIDDLE - 60);
    const steer = () => press(game, 'left');
    expect(healthLostTo(game, 'hiveTitanBreath', { ticks: BREATH.over, steer })).toBe(0);
  });

  it('closes his rings over who stands on the side each leaves open', () => {
    const game = duelWithHiveTitan();
    heroAt(game, MIDDLE - 60);
    const { player } = game;
    const steer = (_i, { rings, left, right }) => {
      const [ring] = rings;
      if (ring) {
        stand(game, player, (left + right) / 2 + ring.gap * 70);
      }
    };
    const ticks = RINGS.first + RINGS.every * 2 + RINGS.closed;
    expect(healthLostTo(game, 'hiveTitanLastRing', { ticks, steer })).toBe(0);
  });

  it('strikes with a ring who stands on its closed side', () => {
    const game = duelWithHiveTitan();
    heroAt(game, MIDDLE - 60);
    const steer = (i, { rings: [ring], left, right }) => {
      if (ring && i < RINGS.first + RINGS.wait) {
        stand(game, game.player, (left + right) / 2 - ring.gap * 70);
      }
    };
    const ticks = RINGS.first + RINGS.closed;
    expect(healthLostTo(game, 'hiveTitanLastRing', { ticks, steer })).toBeGreaterThan(0);
  });
});

describe('the gongs of the sanctuary', () => {
  beforeEach(() => {
    Math.random = seededRandom(32);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  function strikeLeftGong(game) {
    heroAt(game, LEFT_GONG - sanctuary.left - 20);
    startMove(game, game.boss, 'hiveTitanDrift');
    press(game, 'light');
    runTicks(game, 1);
    release(game, 'light');
    runTicks(game, 14);
  }

  it('only stir while they are not ready', () => {
    const game = duelWithHiveTitan();
    strikeLeftGong(game);
    const [gong] = game.boss.duel.gongs;
    expect(gong.dull).toBe(true);
    expect(game.boss.move.id).toBe('hiveTitanDrift');
  });

  it('take up the light one at a time, the further from the hero', () => {
    const game = duelWithHiveTitan();
    heroAt(game, 330);
    game.boss.duel.gongAt = 0;
    startMove(game, game.boss, 'hiveTitanDrift');
    runTicks(game, DRIFT.over - 4);
    expect(game.boss.duel.gongs.map(({ ready }) => ready)).toEqual([true, false]);
  });

  it('stun him when one that is ready is struck, and are spent then', () => {
    const game = duelWithHiveTitan();
    game.boss.duel.gongs[0].ready = true;
    strikeLeftGong(game);
    const { boss } = game;
    expect(boss.move.id).toBe('hiveTitanStunned');
    expect(boss.move.exposed).toBe(true);
    expect(boss.duel.gongs[0].ready).toBe(false);
    stand(game, game.player, at(330));
    runTicks(game, STUN.wake - 30);
    expect(boss.move.id).toBe('hiveTitanStunned');
    expect(boss.duel.face.y).toBeGreaterThan(boss.duel.home.y + 6);
    runTicks(game, 60);
    expect(boss.move.id).not.toBe('hiveTitanStunned');
  });
});
