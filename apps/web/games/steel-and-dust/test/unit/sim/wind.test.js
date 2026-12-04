import { afterEach, describe, expect, it } from 'vitest';
import { layoutWind } from '../../../src/data/missions/wind-layout.js';
import { updateWind, windState } from '../../../src/sim/stage/wind.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPlayingGame } from '../../support/test-game.js';

// a game on a road of one zone with this wind, its screen locked; the road is taken off the list
// again after each test
function windyGame(wind) {
  const game = createPlayingGame();
  const zone = { ...missionOf(game).zones[0], wind: layoutWind(wind, 0) };
  game.missionIndex = MISSIONS.length;
  MISSIONS.push({ ...missionOf({ missionIndex: 0 }), zones: [zone] });
  game.arena = { left: 0, right: 384 };

  return game;
}

const MISSION_COUNT = MISSIONS.length;

describe('the wind of a zone', () => {
  afterEach(() => {
    MISSIONS.length = MISSION_COUNT;
  });

  it('is calm, warns, then gusts on its own beat', () => {
    const game = windyGame({ strength: 1, period: 100, gust: 20, warn: 30, cover: [[0, 40]] });

    game.tickCount = 10;
    expect(windState(game).phase).toBe('calm');

    game.tickCount = 60;
    expect(windState(game).phase).toBe('warning');

    game.tickCount = 90;
    expect(windState(game)).toMatchObject({ phase: 'gusting', strength: 1 });
  });

  it('pushes whoever stands in the open toward +x, and not under cover or in the air', () => {
    const game = windyGame({ strength: 2, period: 100, gust: 20, warn: 30, cover: [[0, 40]] });

    game.tickCount = 90;
    game.player.x = 100;

    updateWind(game);
    expect(game.player.x).toBe(102);

    game.player.x = 20;
    updateWind(game);
    expect(game.player.x).toBe(20);

    Object.assign(game.player, { x: 100, airborne: true });
    updateWind(game);
    expect(game.player.x).toBe(100);

    Object.assign(game.player, { x: 100, airborne: false, invincible: 30 });
    updateWind(game);
    expect(game.player.x).toBe(100);
  });
});
