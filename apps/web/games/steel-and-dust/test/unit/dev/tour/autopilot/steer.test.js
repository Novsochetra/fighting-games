import { describe, expect, it } from 'vitest';

import { createMemory } from '../../../../../dev/tour/src/autopilot/drive.js';
import { steer } from '../../../../../dev/tour/src/autopilot/steer.js';
import { startPlay } from '../../../../../src/sim/stage/flow.js';
import { createScenarioGame } from '../../../../support/game-driver.js';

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
