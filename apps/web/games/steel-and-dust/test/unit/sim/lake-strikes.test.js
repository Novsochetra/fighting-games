import { describe, expect, it } from 'vitest';
import { createBreakables } from '../../../src/sim/hazards/breakables.js';
import { createFences } from '../../../src/sim/hazards/fences.js';
import { dropBomb } from '../../../src/sim/hazards/gyro-bombs.js';
import { launchGyro } from '../../../src/sim/hazards/gyro.js';
import { strikeLakeProps } from '../../../src/sim/hazards/lake-strikes.js';
import { createLootGame } from '../../support/loot-game.js';

const AREA = { x: 180, y: 140, width: 50, height: 44 };

function propsGame() {
  const { game } = createLootGame();
  game.fences = createFences([{ x: 200, y: 184 }]);
  game.breakables = createBreakables([{ x: 215, y: 184, kind: 'barrel' }]);

  return game;
}

describe("the hero's blows on the lake's props", () => {
  it('count once for every swing, however many ticks the swing is out', () => {
    const game = propsGame();
    const struck = new Set();

    for (let i = 0; i < 30; i++) {
      strikeLakeProps(game, AREA, { direction: 1, struck });
    }

    expect(game.fences[0].hits).toBe(1);
    expect(game.breakables[0].hits).toBe(1);
  });

  it('hit back a falling bomb they reach', () => {
    const game = propsGame();
    dropBomb(game, { x: 200, y: 160 });

    strikeLakeProps(game, AREA, { direction: -1, struck: null });
    expect(game.lakeRaid.bombs[0].batted).toBe(true);
  });

  it('reach a gyrocopter in a swing, once a swing, and bring it down at the second', () => {
    const game = propsGame();
    launchGyro(game);
    const gyro = Object.assign(game.lakeRaid.gyro, { x: 200, y: 160 });

    const first = new Set();
    for (let i = 0; i < 10; i++) {
      strikeLakeProps(game, AREA, { direction: 1, struck: first });
    }

    expect(gyro.hits).toBe(1);
    gyro.cooldown = 0;
    strikeLakeProps(game, AREA, { direction: 1, struck: new Set() });
    expect(gyro.state).toBe('downed');
  });
});
