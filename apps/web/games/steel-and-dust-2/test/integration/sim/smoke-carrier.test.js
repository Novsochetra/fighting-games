import { afterEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { SMOKE_CARRIER_TUNING as TUNING } from '../../../src/data/smoke-carrier.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { leaveSmoke } from '../../../src/sim/hazards/smoke-clouds.js';
import { smokeOut } from '../../../src/sim/hazards/smoke-pots.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

// a Smoke Carrier `distance` ahead of a hero on the same road, resting unless `rest` says not
function facing(distance, { rest = 1000 } = {}) {
  const game = createPlayingGame();
  const { player } = game;
  Object.assign(player, { x: 100, facing: 1, invincible: 0 });
  const smoker = spawnRaiderAt(game, 'smoker', { x: 100 + distance, y: player.y });
  smoker.ai.cooldown = rest;

  return { game, player, smoker };
}

function cloudOf({ game, player, smoker }, ahead) {
  leaveSmoke(game, { x: player.x + ahead, y: player.y });
  const cloud = game.smokeClouds.at(-1);
  cloud.owner = smoker;

  return cloud;
}

afterEach(() => {
  Math.random = originalRandom;
});

describe("the Smoke Carrier's pot", () => {
  it('flies over and leaves a cloud of his short of the hero, hurting no one', () => {
    const { game, player, smoker } = facing(130);
    const hp = player.hp;
    startMove(game, smoker, 'smokeLob');
    runTicks(game, moveLength(ENEMY_MOVES.smokeLob) + 30);
    const [cloud] = game.smokeClouds;

    expect(game.smokeClouds).toHaveLength(1);
    expect(cloud.owner).toBe(smoker);
    expect(cloud.x - player.x).toBeGreaterThan(TUNING.short - 25);
    expect(cloud.x - player.x).toBeLessThan(TUNING.short + 15);
    expect(player.hp).toBe(hp);
  });

  it('leaves no more than two clouds of his at once however long he works', () => {
    const { game, player, smoker } = facing(130, { rest: 0 });
    let most = 0;
    let thrown = 0;
    for (let i = 0; i < 900; i++) {
      player.invincible = 2;
      runTicks(game, 1);
      most = Math.max(most, smokeOut(game, smoker));
      thrown += smoker.move?.id === 'smokeLob' && smoker.moveTime === 1 ? 1 : 0;
    }

    expect(thrown).toBeGreaterThan(1);
    expect(most).toBeLessThanOrEqual(TUNING.mostClouds);
  });
});

describe("the Smoke Carrier's fan", () => {
  it('creeps his cloud one block on toward the hero', () => {
    const fight = facing(130);
    const cloud = cloudOf(fight, 60);
    const still = cloudOf(fight, 160);
    startMove(fight.game, fight.smoker, 'smokeFan');
    const before = [cloud.x, still.x];
    runTicks(fight.game, moveLength(ENEMY_MOVES.smokeFan));
    const drift = before[1] - still.x;

    expect(before[0] - cloud.x - drift).toBeCloseTo(TUNING.creep, 0);
    expect(cloud.fanned).toBe(true);
    expect(still.fanned).toBeUndefined();
  });

  it('is raised for a cloud that has had time to well up', () => {
    const fight = facing(130, { rest: 0 });
    fight.smoker.ai.potAt = 1e6;
    cloudOf(fight, 60);
    runTicks(fight.game, TUNING.fanAfter + 2);

    expect(fight.smoker.move?.id).toBe('smokeFan');
  });
});

describe('the Smoke Carrier in a fight', () => {
  it('only pushes with the fan a hero who comes close, who keeps his feet', () => {
    const { game, player, smoker } = facing(22, { rest: 0 });
    const hp = player.hp;
    runTicks(game, 2);

    expect(smoker.move?.id).toBe('smokeShove');

    runTicks(game, ENEMY_MOVES.smokeShove.startup + ENEMY_MOVES.smokeShove.active);

    expect(hp - player.hp).toBe(ENEMY_MOVES.smokeShove.damage);
    expect(player.state).not.toBe('down');
  });

  it('draws a raider waiting his turn to stand in his smoke', () => {
    Math.random = () => 0.9;
    const fight = facing(140);
    const { game, player } = fight;
    const raider = spawnRaiderAt(game, 'grunt', { x: player.x + 80, y: player.y });
    raider.ai.cooldown = 1000;
    cloudOf(fight, 52);
    runTicks(game, 90);

    expect(Math.abs(raider.x - player.x - 52)).toBeLessThan(14);
  });
});
