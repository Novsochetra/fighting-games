import { afterEach, describe, expect, it } from 'vitest';
import { BAT_STREAM } from '../../../src/data/bat-stream.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { callBatStream, flamesLean, streamShares } from '../../../src/sim/hazards/bat-stream.js';
import { updateBatStream } from '../../../src/sim/hazards/bat-flurry.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';
import { putOnBatRoad, standAt } from '../../support/bat-road.js';

const MISSION_COUNT = MISSIONS.length;

function batGame(change) {
  const { game, sounds } = createLootGame();
  const { left } = putOnBatRoad(game, change);
  standAt(game, game.player, left + 40);
  game.arena = { left, right: left + 384 };

  return { game, left, sounds, stream: game.batStream };
}

function wait(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateBatStream(game);
  }
}

function fight(game, waveIndex) {
  spawnEnemy(game, 'knife', game.player.x + 60);
  game.stage.waveIndex = waveIndex;
}

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe('the bat stream', () => {
  it('is not there on a road without one', () => {
    const { game } = createLootGame();

    expect(game.batStream).toBeNull();
    expect(callBatStream(game)).toBe(false);
    expect(streamShares(game)).toEqual({ lean: 0, dark: 0, push: 0 });
  });

  it('warns, crosses and clears', () => {
    const { game, stream, sounds } = batGame();

    callBatStream(game, { lasts: 170 });
    expect(stream.phase).toBe('warn');
    wait(game, BAT_STREAM.warn);
    expect(stream.phase).toBe('cross');
    wait(game, 170);
    expect(stream.phase).toBe('clear');
    wait(game, BAT_STREAM.clear);
    expect(stream.phase).toBe('calm');
    expect(soundKeys(sounds)).toEqual(['batsStir', 'batsCross', 'batsCross']);
  });

  it('leans every flame before the light sinks, and never pushes at once', () => {
    const { game } = batGame();

    callBatStream(game, { lasts: 170 });
    wait(game, BAT_STREAM.warn - 1);
    expect(flamesLean(game)).toBe(true);
    expect(streamShares(game)).toMatchObject({ dark: 0, push: 0 });
    wait(game, 5);
    expect(streamShares(game).push).toBeLessThan(0.2);
    wait(game, 60);
    expect(streamShares(game)).toEqual({ lean: 1, dark: 1, push: 1 });
    wait(game, 170 - 64);
    expect(streamShares(game).push).toBe(0);
  });

  it('comes on its rhythm in the waves it is written for, and only while they are fought', () => {
    const { game, stream } = batGame();

    fight(game, 0);
    wait(game, 99);
    expect(stream.phase).toBe('calm');
    wait(game, 1);
    expect(stream.phase).toBe('warn');

    const { game: later, stream: last } = batGame();
    fight(later, 2);
    wait(later, 900);
    expect(last.sent).toBe(0);
  });

  it('starts its count again with the next wave, and waits while nobody is left', () => {
    const { game, stream } = batGame();

    fight(game, 0);
    wait(game, 90);
    game.fighters = [game.player];
    wait(game, 300);
    expect(stream.sent).toBe(0);
    fight(game, 1);
    wait(game, 99);
    expect(stream.sent).toBe(0);
    wait(game, 1);
    expect(stream.sent).toBe(1);
  });

  it('comes once as a hero passes the spot it is called at', () => {
    const { game, left, stream } = batGame();

    standAt(game, game.player, left + 1110);
    wait(game, 1);
    expect(stream).toMatchObject({ phase: 'warn', lasts: 120 });
    wait(game, 900);
    expect(stream.sent).toBe(1);
  });
});

describe('a flurry called while one crosses', () => {
  it('keeps it going for as long again', () => {
    const { game, stream } = batGame();

    callBatStream(game, { lasts: 170 });
    wait(game, BAT_STREAM.warn + 40);
    callBatStream(game, { lasts: 170 });
    expect(stream).toMatchObject({ phase: 'cross', lasts: 210, again: null });
  });

  it('follows it instead once its last bats have set out', () => {
    const { game, stream } = batGame();

    callBatStream(game, { lasts: 170 });
    wait(game, BAT_STREAM.warn + 150);
    callBatStream(game, { lasts: 130 });
    expect(stream.lasts).toBe(170);
    wait(game, 20 + BAT_STREAM.clear);
    expect(stream).toMatchObject({ phase: 'warn', lasts: 130, sent: 2, again: null });
  });
});

describe('the zones of a road with bats', () => {
  it('leaves the bats behind with their zone', () => {
    const { game, stream } = batGame();

    callBatStream(game);
    wait(game, 100);
    game.stage.zoneIndex = 1;
    wait(game, 1);
    expect(stream.phase).toBe('calm');
    expect(callBatStream(game)).toBe(false);
  });
});
