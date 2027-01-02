import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { LOOT_TIME } from '../../../src/data/loot.js';
import {
  missionAtPlace,
  openReleasedRoad,
  openWholeRoad,
  RELEASED,
} from '../../../src/data/missions/road.js';
import { sanitizeSavedRun, storedRun } from '../../../src/data/saved-run.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import {
  quitToTitle,
  resumeCheckpoint,
  selectMission,
  startPlay,
} from '../../../src/sim/stage/flow.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { endRun } from '../../../src/sim/stage/run-end.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { CLEAR_TICKS, stageClear } from '../../../src/sim/stage/stage-clear.js';
import { continueSavedLabel, overNoteHtml } from '../../../src/ui/menus/menu-text.js';
import { reachedLine } from '../../../src/ui/share/share-text.js';
import { createPlayingGame, createTestGame, runTicks } from '../../support/test-game.js';

// a boss may take this long to fall apart before its loot lies there (the False Naga 320)
const LONGEST_FALL = 400;

beforeEach(() => openReleasedRoad());
afterEach(openWholeRoad);

describe('a run on the released road', () => {
  it('starts on its first mission, called Mission 1', () => {
    const game = createPlayingGame();

    expect(missionOf(game).theme).toBe(RELEASED[0]);
    expect(game.banner.text).toBe('Mission 1');
    expect(overNoteHtml(game)).toContain('Mission <b>1</b>');
  });

  it('comes back to that mission from the title', () => {
    const game = createPlayingGame();
    quitToTitle(game);

    expect(missionOf(game).theme).toBe(RELEASED[0]);
  });

  it('goes on from each mission to the next, called by its place', () => {
    const game = createPlayingGame();

    RELEASED.slice(1).forEach((theme, i) => {
      stageClear(game);
      expect(game.banner.text).toBe('Mission complete');
      runTicks(game, CLEAR_TICKS + 1);

      expect(missionOf(game).theme).toBe(theme);
      expect(game.banner.text).toBe(`Mission ${i + 2}`);
    });
  });

  it('is all clear once its last mission is, and goes on the board by its place', () => {
    const game = createPlayingGame();
    selectMission(game, missionAtPlace(RELEASED.length).index);
    game.score = 900;
    stageClear(game);
    endRun(game, true);

    expect(game.banner.text).toBe('All clear');
    expect(game.lastRun.mission).toBe(RELEASED.length);
    expect(reachedLine(game.lastRun)).toMatch(/clear!$/);
  });

  it('is all clear once the boss of its last mission falls and the loot is in', () => {
    const last = missionAtPlace(RELEASED.length);
    const game = createPlayingGame();
    selectMission(game, last.index);
    startPlay(game);
    spawnEnemy(game, last.boss, 1);
    game.boss.entering = false;
    knockOut(game, game.boss, 1);
    runTicks(game, 60);

    expect(game.lootTime).toBeGreaterThan(0);

    runTicks(game, LOOT_TIME.limit + CLEAR_TICKS + LONGEST_FALL);

    expect(game.banner.text).toBe('All clear');
    expect(game.mode).toBe('clear');
    expect(game.missionIndex).toBe(last.index);
  });

  it('goes on from a saved run, and drops one saved on a mission still being made', () => {
    const { checkpoint } = createPlayingGame();
    const kept = sanitizeSavedRun(storedRun(checkpoint));
    const game = createTestGame({ checkpoint: kept });
    resumeCheckpoint(game);

    expect(continueSavedLabel(kept)).toBe('Continue mission 1');
    expect(missionOf(game).theme).toBe(RELEASED[0]);
    expect(sanitizeSavedRun({ ...checkpoint, mission: 0 })).toBeNull();
  });
});
