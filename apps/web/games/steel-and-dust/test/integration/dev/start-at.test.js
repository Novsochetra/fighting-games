import { describe, expect, it, vi } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { startAt } from '../../../src/sim/stage/start-at.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { createScenarioGame } from '../../support/game-driver.js';
import { tick } from '../../../src/sim/tick.js';
import { saveCheckpoint, saveFall } from '../../../src/sim/stage/checkpoint.js';
import { enterNextMission } from '../../../src/sim/stage/flow.js';
import { testPlayPorts } from '../../../src/boot/map-start.js';
import { readMarks } from '../../../../../packages/map/src/play-marks.js';
import { endRun } from '../../../src/sim/stage/run-end.js';

describe('playing a road from a spot, as the map editor asks', () => {
  it('stands the hero on the ground there, in the zone it lies in, and plays', () => {
    const game = createScenarioGame('moss');
    const road = missionAt(1);
    const third = road.zones[2];
    const x = third.at + 20;

    startAt(game, { mission: 1, x });

    expect(game).toMatchObject({ mode: 'play', missionIndex: 1 });
    expect(game.stage.zoneIndex).toBe(2);
    expect(game.player.x).toBe(x);
    expect(game.player.y).toBe(groundAt(game.terrain, x));
    expect(game.camera.x).toBeGreaterThan(x - VIEW_WIDTH);
    expect(game.camera.x).toBeLessThan(x);

    for (let i = 0; i < 120; i++) {
      tick(game);
    }

    expect(game.mode).toBe('play');
    expect(game.arena).toMatchObject({ left: third.left });
  });

  it('keeps a spot past either end of the road on it', () => {
    const game = createScenarioGame('moss');

    startAt(game, { mission: 0, x: 99999 });

    expect(game.player.x).toBe(missionAt(0).length);
    expect(game.stage.zoneIndex).toBe(missionAt(0).zones.length - 1);
  });

  it("keeps nothing of the test run in the player's saved run, records or boards", () => {
    const game = createScenarioGame('moss');
    const kept = ['saveRun', 'saveRecords', 'saveLeaderboard', 'runStarted'];
    const ports = Object.fromEntries(kept.map((name) => [name, vi.fn()]));
    Object.assign(game.io, ports, { now: () => 0, announce: () => {} });
    game.settings.training = false;
    game.checkpoint = { mission: 0 };

    startAt(game, { mission: 1, x: 900 });
    saveCheckpoint(game);
    saveFall(game);
    enterNextMission(game);
    game.score = 500;
    endRun(game, false);

    for (const name of kept) {
      expect(ports[name], name).not.toHaveBeenCalled();
    }
  });

  it('marks where a hero dies in a test play, for the map editor', () => {
    const values = new Map();
    const storage = {
      getItem: (key) => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value),
    };
    const game = createScenarioGame('moss');
    startAt(game, { mission: 2, x: 700 }, testPlayPorts(storage));

    Object.assign(game.player, { hp: 0, state: 'ko', airborne: false, stateTime: 81 });
    tick(game);

    expect(game.mode).toBe('over');
    expect(readMarks(storage, 'steel-and-dust')).toEqual([
      { map: 2, kind: 'death', x: 700, y: Math.round(game.player.y) },
    ]);
  });
});
