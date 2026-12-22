import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { DRIFT_LOG } from '../../../src/data/lake-hazards.js';
import { launchDriftLog, updateDriftLogs } from '../../../src/sim/hazards/drift-logs.js';
import { createChaseGame, raiderOn } from '../../support/lake-game.js';

function logAt(game, x) {
  launchDriftLog(game);
  const log = game.lakeRaid.logs.at(-1);
  log.x = x;

  return log;
}

describe('a log drifting down on the convoy', () => {
  it('comes in from ahead of the screen and drifts against the convoy', () => {
    const { game } = createChaseGame();
    launchDriftLog(game);
    const [log] = game.lakeRaid.logs;
    const x = log.x;

    expect(x).toBeGreaterThan(game.camera.x + 384);
    updateDriftLogs(game);
    expect(log.x).toBe(x + DRIFT_LOG.speed);
  });

  it('knocks the hero back when it reaches the feet, once a pass', () => {
    const { game } = createChaseGame();
    const hp = game.player.hp;
    logAt(game, game.player.x + DRIFT_LOG.halfWidth);

    updateDriftLogs(game);
    expect(game.player.hp).toBeLessThan(hp);
    expect(game.player.vx).toBeLessThan(0);

    const after = game.player.hp;
    updateDriftLogs(game);
    expect(game.player.hp).toBe(after);
  });

  it('passes under a hero who has jumped clear of its top', () => {
    const { game } = createChaseGame();
    const hp = game.player.hp;
    Object.assign(game.player, { airborne: true, y: game.player.y - DRIFT_LOG.height - 2 });
    logAt(game, game.player.x);

    updateDriftLogs(game);
    expect(game.player.hp).toBe(hp);
  });

  it('sweeps a raider in its way overboard, for a bonus', () => {
    const { game, deck } = createChaseGame();
    const raider = raiderOn(game, 'grunt', { x: deck.x + 80, y: deck.y });
    logAt(game, raider.x + 10);

    updateDriftLogs(game);
    expect(raider.state).toBe('ko');
    expect(raider.y).toBe(LAKE.level);
    expect(game.score).toBeGreaterThanOrEqual(DRIFT_LOG.sweepBonus);
  });

  it('is let go once it has drifted off the back of the screen', () => {
    const { game } = createChaseGame();
    logAt(game, game.camera.x - DRIFT_LOG.halfWidth - 61);

    updateDriftLogs(game);
    expect(game.lakeRaid.logs).toEqual([]);
  });

  it('is hopped by a raider on its feet who sees it coming', () => {
    const { game, deck } = createChaseGame();
    const raider = raiderOn(game, 'grunt', { x: deck.x + 80, y: deck.y });
    Object.assign(raider, { state: 'idle', ai: { ...raider.ai, cooldown: 99 } });
    logAt(game, raider.x + DRIFT_LOG.halfWidth + 10);

    updateDriftLogs(game);
    expect(raider.airborne).toBe(true);
    expect(raider.vy).toBe(DRIFT_LOG.hopVy);
  });

  it('sweeps off a raider the hero has stunned, who cannot hop it', () => {
    const { game, deck } = createChaseGame();
    const raider = raiderOn(game, 'grunt', { x: deck.x + 80, y: deck.y });
    raider.state = 'hurt';
    logAt(game, raider.x + DRIFT_LOG.halfWidth + 10);

    for (let i = 0; i < 30; i++) {
      updateDriftLogs(game);
    }

    expect(raider.state).toBe('ko');
  });
});

describe('what a flood carries down', () => {
  const flotsam = { sheet: 'pdCanalDrift', frames: [0, 1, 2] };

  it('comes with pictures of its own, one after another', () => {
    const { game } = createChaseGame();
    for (const count of [0, 1, 2, 3]) {
      launchDriftLog(game, { flotsam, count });
    }

    expect(game.lakeRaid.logs.map((log) => log.art)).toEqual([
      { name: 'pdCanalDrift', frame: 0 },
      { name: 'pdCanalDrift', frame: 1 },
      { name: 'pdCanalDrift', frame: 2 },
      { name: 'pdCanalDrift', frame: 0 },
    ]);
  });

  it('never starts where the far landing stands', () => {
    const { game } = createChaseGame();
    game.camera.x = game.terrain.water.find((span) => span.lake).to - 300;
    launchDriftLog(game, { flotsam });
    expect(game.lakeRaid.logs).toEqual([]);

    launchDriftLog(game);
    expect(game.lakeRaid.logs[0].art).toBeUndefined();
  });
});
