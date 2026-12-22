import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { YEAK_KIT } from '../../../src/data/enemies/boss-kits/yeak.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { holdsClubHigh } from '../../../src/sim/bosses/yeak-cues.js';
import { runTicks } from '../../support/test-game.js';
import { COURT, ROAD, playMove, yeakGame } from '../../support/yeak-game.js';

const originalRandom = Math.random;
const JUMP_TICKS = 38;
const STONE = [
  [160, 0],
  [160, 16],
  [192, 16],
  [192, 0],
];

function think({ distance, share = 1, greeted = true }) {
  const { game, boss } = yeakGame({ at: 120 + distance });
  game.missionIndex = COURT;
  boss.ai.cooldown = 0;
  boss.ai.kit.greeted = greeted;
  boss.hp = share * boss.maxHp;
  thinkKitBoss(game, boss, { kit: YEAK_KIT, distance });

  return boss;
}

function hurtBy(id, { at, ground, y = null }) {
  const { game, boss } = yeakGame({ hero: at, ground });
  const { hp } = game.player;
  if (y !== null) {
    game.player.y = y;
  }

  const { startup, active } = playMove(game, boss, id, 1);
  runTicks(game, startup + active);

  return game.player.hp < hp;
}

describe("the Yeak's kit", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it('opens with a roar that strikes nobody, once', () => {
    const boss = think({ distance: 200, greeted: false });

    expect(boss.move.id).toBe('guardianRoar');
    expect(boss.move.hitbox).toBeNull();
    expect(think({ distance: 200 }).move.id).not.toBe('guardianRoar');
  });

  it('sweeps, slams or stamps up close and sends a wave at a hero far off', () => {
    Math.random = () => 0.1;
    expect(think({ distance: 60 }).move.id).toBe('clubSweep');
    Math.random = () => 0.5;
    expect(think({ distance: 60 }).move.id).toBe('clubSlam');
    Math.random = () => 0.9;
    expect(think({ distance: 60 }).move.id).toBe('floodStamp');
    Math.random = () => 0;
    expect(think({ distance: 180 }).move.id).toBe('floodWave');
  });

  it('strikes the flood as he turns at half health, and churns it below 45%', () => {
    expect(think({ distance: 60, share: 0.45 }).move.id).toBe('highWater');

    const { game, boss } = yeakGame({ at: 200 });
    game.missionIndex = COURT;
    Object.assign(boss, { hp: boss.maxHp * 0.3 });
    Object.assign(boss.ai, { cooldown: 0 });
    boss.ai.kit.opened = true;
    thinkKitBoss(game, boss, { kit: YEAK_KIT, distance: 80 });
    expect(boss.move.id).toBe('churning');
  });
});

describe("the ways out of the Yeak's blows", () => {
  it('leave a sweep nothing behind a stone, out of its reach or over it', () => {
    expect(hurtBy('clubSweep', { at: 176 })).toBe(true);
    expect(hurtBy('clubSweep', { at: 150, ground: STONE })).toBe(false);
    expect(hurtBy('clubSweep', { at: 130 })).toBe(false);
  });

  it('put a stone between him and the hero to any use of his club', () => {
    expect(hurtBy('clubSlam', { at: 172 })).toBe(true);
    expect(hurtBy('clubSlam', { at: 152, ground: STONE })).toBe(false);
  });

  it('give every blow a warning longer than it takes to walk out from under his club', () => {
    for (const id of ['clubSlam', 'floodWave', 'clubSweep', 'blockThrow', 'churning']) {
      expect(ENEMY_MOVES[id].startup, id).toBeGreaterThanOrEqual(48);
    }
  });

  it('leave room for a second jump between the slams of his ultimate', () => {
    const { clubLands } = ENEMY_MOVES.churning;
    clubLands.at.slice(1).forEach((at, i) => {
      expect(at - clubLands.at[i]).toBeGreaterThan(JUMP_TICKS * 1.5);
    });
  });

  it('draw the lane of a sweep only as far as the stone that stops it', () => {
    const { game, boss } = yeakGame({ hero: 150, ground: STONE });
    playMove(game, boss, 'clubSweep', 10);

    expect(boss.laneEnd).toBeLessThanOrEqual(boss.x - 184);
    expect(boss.stone.top).toBe(ROAD - 16);
  });
});

describe('the water off his club', () => {
  it('runs while he holds it over his head, before each of his slams', () => {
    const { clubSlam, churning, clubSweep } = ENEMY_MOVES;

    expect(holdsClubHigh(clubSlam, 30)).toBe(true);
    expect(holdsClubHigh(clubSlam, clubSlam.startup + 4)).toBe(false);
    expect(holdsClubHigh(clubSweep, 30)).toBe(false);
    expect(holdsClubHigh(null, 0)).toBe(false);
    for (const at of churning.clubLands.at) {
      expect(holdsClubHigh(churning, at - 10)).toBe(true);
    }
  });
});
