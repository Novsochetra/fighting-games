import { afterEach, describe, expect, it, vi } from 'vitest';
import { ULT_MAX } from '../../../src/config.js';
import { heroById } from '../../../src/data/heroes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enterNextMission } from '../../../src/sim/stage/flow.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createCoopGame, pressFor, releaseFor } from '../../support/coop-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

afterEach(() => {
  vi.restoreAllMocks();
});

// a knock-out plays in slow motion, so the hero lies still well after it
function knockDown(game, hero) {
  knockOut(game, hero, 1);
  runTicks(game, 240);
}

describe('a run for two', () => {
  it('sets both heroes on the first road, each with their own Shade and weapon', () => {
    const game = createCoopGame({ hero: 'moss', partner: 'ember' });
    expect(game.fighters).toEqual([game.player, game.partner]);
    expect(game.partner.heroId).toBe('ember');
    expect(game.partner.weapon.id).toBe(heroById('ember').weapon);
    expect(game.player.weapon.id).toBe(heroById('moss').weapon);
    expect(game.partner.x).toBeLessThan(game.player.x);
  });

  it('moves each hero by their own player only', () => {
    const game = createCoopGame();
    const start = { player: game.player.x, partner: game.partner.x };
    pressFor(game.coop.input, 'left');
    runTicks(game, 30);
    releaseFor(game.coop.input, 'left');
    expect(game.partner.x).toBeLessThan(start.partner - 10);
    expect(game.player.x).toBe(start.player);
  });

  it('sends a raider at the nearer hero', () => {
    const game = createCoopGame();
    game.partner.x = game.player.x + 150;
    const raider = spawnRaiderAt(game, 'grunt', { x: game.player.x + 120, y: game.player.y });
    runTicks(game, 2);
    expect(raider.facing).toBe(1);
  });

  it('gets a hero who falls with a life left straight back up, with no menu', () => {
    const game = createCoopGame();
    const lives = game.lives;
    knockDown(game, game.partner);
    expect(game.mode).toBe('play');
    expect(game.lives).toBe(lives - 1);
    expect(game.partner.state).not.toBe('ko');
    expect(game.partner.hp).toBe(game.partner.maxHp);
  });

  it('leaves a hero down with no life left, and ends the run once both are down', () => {
    const saveRun = vi.fn();
    const saveLeaderboard = vi.fn();
    const game = createCoopGame({ io: { saveRun, saveLeaderboard } });
    game.lives = 1;
    game.score = 900;
    knockDown(game, game.partner);
    expect(game.partner.out).toBe(true);
    expect(game.mode).toBe('play');
    knockDown(game, game.player);
    expect(game.mode).toBe('over');
    expect(game.lastRun).toBeNull();
    expect(saveLeaderboard).not.toHaveBeenCalled();
    expect(saveRun).not.toHaveBeenCalled();
  });

  it('stops the world for the partner while their ultimate cuts in', () => {
    const game = createCoopGame({ partner: 'blue' });
    game.ultMeter = ULT_MAX;
    pressFor(game.input, 'right');
    pressFor(game.coop.input, 'ult');
    runTicks(game, 1);
    expect(game.partner.state).toBe('ult');
    expect(game.ultFreeze).toBeGreaterThan(0);
    const frozenAt = game.player.x;
    runTicks(game, 5);
    expect(game.player.x).toBe(frozenAt);
  });

  it('takes the partner off the road while the player runs between roads, and back on after', () => {
    const game = createCoopGame();
    enterNextMission(game);
    runTicks(game, 1);
    expect(game.partner.away).toBe(true);
    expect(game.fighters).not.toContain(game.partner);
    for (let i = 0; i < 600 && game.gateRun; i++) {
      runTicks(game, 1);
    }

    runTicks(game, 1);
    expect(game.gateRun).toBeNull();
    expect(game.fighters).toContain(game.partner);
    expect(Math.abs(game.partner.x - game.player.x)).toBeLessThan(40);
  });

  it('keeps a saved run for one as it was', () => {
    const checkpoint = {
      mission: 4,
      score: 100,
      coins: 0,
      playTime: 9,
      continues: 0,
      lives: 3,
      ultMeter: 0,
    };
    const saveRun = vi.fn();
    const runStarted = vi.fn();
    const game = createCoopGame({ checkpoint, io: { saveRun, runStarted } });
    enterNextMission(game);
    expect(saveRun).not.toHaveBeenCalled();
    expect(runStarted).not.toHaveBeenCalled();
    expect(game.checkpoint).toEqual(checkpoint);
  });

  it('clears the first road with two heroes fighting side by side', () => {
    vi.spyOn(Math, 'random').mockImplementation(seededRandom(1));
    const game = createCoopGame();
    const [one, two] = [game.input, game.coop.input];
    for (
      let time = 0;
      time < 60 * 60 * 10 && game.missionIndex === 0 && game.mode === 'play';
      time++
    ) {
      one.held.right = time % 400 < 300;
      one.held.left = !one.held.right && time % 400 > 350;
      two.held.right = time % 500 < 350;
      one.pressed.light = time % 9 === 0;
      two.pressed.light = time % 11 === 0;
      two.pressed.heavy = time % 97 === 0;
      one.pressed.jump = two.pressed.jump = time % 40 === 0;
      one.pressed.ult = two.pressed.ult = time % 301 === 0;
      runTicks(game, 1);
    }

    expect(game.missionIndex).toBe(1);
  });
});
