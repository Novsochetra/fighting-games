import { describe, expect, it } from 'vitest';

import {
  foesHealth,
  knockOutFoes,
  nearestFoe,
  standingFoes,
} from '../../../../../dev/tour/src/autopilot/foes.js';
import { VIEW_WIDTH } from '../../../../../src/config.js';
import { startPlay } from '../../../../../src/sim/stage/flow.js';
import { spawnRaiderAt } from '../../../../../src/sim/stage/spawn-enemy.js';
import { createScenarioGame } from '../../../../support/game-driver.js';

function playing() {
  const game = createScenarioGame('moss', 0);
  startPlay(game);
  game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');

  return game;
}

const raiderAt = (game, x) => spawnRaiderAt(game, 'grunt', { x, y: game.player.y });

describe('the raiders the autopilot sees', () => {
  it('counts only the standing ones on screen', () => {
    const game = playing();
    const near = raiderAt(game, game.player.x + 120);
    raiderAt(game, game.camera.x + VIEW_WIDTH + 60);
    raiderAt(game, game.player.x + 60).state = 'ko';

    expect(standingFoes(game)).toEqual([near]);
  });

  it('picks the nearest one to the hero', () => {
    const game = playing();
    raiderAt(game, game.player.x + 150);
    const near = raiderAt(game, game.player.x + 40);

    expect(nearestFoe(game)).toBe(near);
  });

  it('passes over one still coming up on his boat only where there is one deck to stand on', () => {
    const game = playing();
    const far = raiderAt(game, game.player.x + 150);
    const near = raiderAt(game, game.player.x + 40);
    near.aboard = {};

    expect(nearestFoe(game)).toBe(near);

    game.terrain = { ...game.terrain, water: [{ from: 0, to: 2000, footing: game.player.y }] };

    expect(nearestFoe(game)).toBe(far);
  });

  it('adds up their health', () => {
    const game = playing();
    const first = raiderAt(game, game.player.x + 80);
    const second = raiderAt(game, game.player.x + 140);

    expect(foesHealth(game)).toBe(first.hp + second.hp);
  });

  it('knocks them all out, away from the hero', () => {
    const game = playing();
    const raider = raiderAt(game, game.player.x + 80);

    knockOutFoes(game);

    expect(raider).toMatchObject({ hp: 0, state: 'ko' });
    expect(raider.vx).toBeGreaterThan(0);
    expect(standingFoes(game)).toEqual([]);
  });
});
