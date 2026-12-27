import { describe, expect, it } from 'vitest';

import { createMemory, drive } from '../../../../../dev/tour/src/autopilot/drive.js';
import { steer } from '../../../../../dev/tour/src/autopilot/steer.js';
import { FENCE } from '../../../../../src/data/lake-hazards.js';
import { startPlay } from '../../../../../src/sim/stage/flow.js';
import { BED, RIDE, keepAlive, rideGame, useRide } from '../../../../support/baray-ride.js';
import { createScenarioGame } from '../../../../support/game-driver.js';

useRide();

function playing() {
  const game = createScenarioGame('moss', 0);
  startPlay(game);
  game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');

  return game;
}

const raiderAt = (game, gap) => ({
  side: 'enemy',
  state: 'idle',
  hp: 30,
  x: game.player.x + gap,
  y: game.player.y,
});

describe('the autopilot', () => {
  it('runs on down an empty road', () => {
    expect(steer(playing(), createMemory(), null)).toMatchObject({ move: 1, nudge: false });
  });

  it('walks up to a raider and strikes once in reach', () => {
    const game = playing();
    game.fighters.push(raiderAt(game, 120));
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, light: false });

    game.fighters[game.fighters.length - 1].x = game.player.x - 10;
    game.player.facing = -1;
    game.tickCount = 16;
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 0, light: true });
  });

  it('jumps when held up, and asks to be stepped on when that fails', () => {
    const game = playing();
    expect(steer(game, { ...createMemory(), still: 23 }, null).jump).toBe(true);
    expect(steer(game, { ...createMemory(), still: 301 }, null).nudge).toBe(true);
  });

  it('strikes at stakes across his way, but not at ones already down', () => {
    const game = playing();
    const fence = { x: game.player.x + 14, y: game.player.y, hits: 0 };
    Object.assign(game, { fences: [fence], tickCount: 16 });
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, light: true });

    fence.hits = FENCE.hits;
    expect(steer(game, createMemory(), null).light).toBe(false);
  });

  it('strikes at stakes between him and a raider out of reach', () => {
    const game = playing();
    game.fighters.push(raiderAt(game, 120));
    const fence = { x: game.player.x + 14, y: game.player.y, hits: 0 };
    Object.assign(game, { fences: [fence], tickCount: 16 });

    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, light: true });
    fence.x = game.player.x - 14;
    expect(steer(game, createMemory(), null).light).toBe(false);
  });

  it('runs on over thorns on the floor under him', () => {
    const game = playing();
    const fence = { x: game.player.x + 14, y: game.player.y + 48, hits: 0, ownFloor: true };
    Object.assign(game, { fences: [fence], tickCount: 16 });

    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, light: false });
  });

  it('strikes at no gate that stands over his head, at the top of a stair', () => {
    const game = playing();
    const fence = { x: game.player.x + 14, y: game.player.y - 56, hits: 0 };
    Object.assign(game, { fences: [fence], tickCount: 16 });

    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, light: false });
  });

  it('jumps thorns trodden low, and leaves them standing', () => {
    const game = playing();
    const fence = { x: game.player.x + 14, y: game.player.y, hits: 0, low: true };
    Object.assign(game, { fences: [fence], tickCount: 16 });
    expect(steer(game, createMemory(), null)).toMatchObject({ jump: true, light: false });

    game.fighters.push(raiderAt(game, 120));
    expect(steer(game, createMemory(), null)).toMatchObject({ jump: true, light: false });
    fence.hits = FENCE.hits;
    expect(steer(game, createMemory(), null).jump).toBe(false);
  });

  it('strikes at stakes on the way to a waiting lift', () => {
    const game = playing();
    const fences = [{ x: game.player.x + 12, y: game.player.y, hits: 0 }];
    Object.assign(game, { fences, tickCount: 16 });
    game.stage.exit = { phase: 'wait', time: 0 };
    const zone = { exit: { x: game.player.x + 100, width: 80 } };

    expect(steer(game, createMemory(), zone)).toMatchObject({ move: 1, light: true });
  });

  it('stands still on a waiting lift', () => {
    const game = playing();
    game.stage.exit = { phase: 'wait', time: 0 };
    const exit = { x: game.player.x - 40, width: 80 };

    expect(steer(game, createMemory(), { exit })).toMatchObject({ move: 0, jump: false });
  });
});

describe('the autopilot on a ride', () => {
  const riding = (extra) => {
    const game = playing();
    game.stage.exit = { phase: 'ride', ...extra };

    return game;
  };

  it('stands still, even with a boss waiting in the zone ahead', () => {
    const game = riding();
    game.fighters.push(raiderAt(game, 60));

    expect(steer(game, createMemory(), null)).toMatchObject({ move: 0, light: false });
  });

  it('fights the raiders who come aboard one that fights, and stands still between them', () => {
    const game = riding({ fights: [] });
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 0 });

    game.fighters.push(raiderAt(game, 60));
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1 });
  });
});

describe('the autopilot on a lake', () => {
  function aboard() {
    const { game, boat } = rideGame(BED);
    boat.sailing = true;
    Object.assign(game.player, { x: boat.x + 30, y: boat.y });
    game.fighters = [game.player];

    return { game, boat };
  }

  it('goes to the middle of a lone deck under way and stands there', () => {
    const { game, boat } = aboard();
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 1, jump: false });

    game.player.x = boat.x + boat.width / 2;
    expect(steer(game, createMemory(), null)).toMatchObject({ move: 0, jump: false });
  });

  it('never jumps off the end of the deck at a raider with no deck in reach', () => {
    const { game, boat } = aboard();
    Object.assign(game.player, { x: boat.x + boat.width - 2, facing: 1 });
    game.fighters.push(raiderAt(game, 160));

    expect(steer(game, createMemory(), null).jump).toBe(false);
  });

  it('crosses with every raider quickly beaten and never falls', () => {
    const { game, boat } = rideGame(BED);
    const memory = createMemory();
    let falls = 0;
    game.lakeRaid.raised = RIDE.zones[BED].dustDevils.map(({ at }) => at);
    keepAlive(game, 2400, () => {
      drive(game, memory, { quickFights: true });
      falls += game.player.y > boat.y + 30 ? 1 : 0;
    });

    expect(boat.hasLanded).toBe(true);
    expect(falls).toBe(0);
  });
});
