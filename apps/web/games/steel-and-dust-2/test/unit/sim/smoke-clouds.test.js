import { afterEach, describe, expect, it } from 'vitest';
import { BAT_STREAM, SMOKE_CLOUD } from '../../../src/data/bat-stream.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { callBatStream } from '../../../src/sim/hazards/bat-stream.js';
import { leaveSmoke } from '../../../src/sim/hazards/smoke-clouds.js';
import { updateStreamHazards } from '../../../src/sim/hazards/stream-hazards.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';
import { putOnBatRoad } from '../../support/bat-road.js';

const MISSION_COUNT = MISSIONS.length;

function wait(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateStreamHazards(game);
  }
}

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe('a cloud of smoke', () => {
  it('lies where its pot broke for three seconds, on any road, and hurts no one', () => {
    const { game, sounds } = createLootGame();
    const { x, y, hp } = game.player;

    leaveSmoke(game, { x, y });
    expect(soundKeys(sounds)).toEqual(['smokePot']);
    wait(game, SMOKE_CLOUD.ticks - 1);
    expect(game.smokeClouds).toHaveLength(1);
    expect(game.player).toMatchObject({ x, hp });
    wait(game, 1);
    expect(game.smokeClouds).toEqual([]);
  });

  it('is carried off to the left by the bats and is gone sooner', () => {
    const { game } = createLootGame();
    putOnBatRoad(game);
    callBatStream(game, { lasts: 2000 });
    wait(game, BAT_STREAM.warn + BAT_STREAM.pushRise);
    leaveSmoke(game, { x: 500, y: 184 });
    wait(game, 60);

    expect(game.smokeClouds[0].x).toBeLessThan(460);
    wait(game, 31);
    expect(game.smokeClouds).toEqual([]);
  });
});
