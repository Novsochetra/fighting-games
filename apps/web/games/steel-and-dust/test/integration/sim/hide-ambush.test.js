import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { createCovers } from '../../../src/sim/hazards/covers.js';
import { pendingAmbushes } from '../../../src/sim/stage/ambush.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const COVER_X = 400;
const TELL = { sprite: 'tuft', period: 120, burst: 'leaves' };

// a zone's wave of three, its first hiding behind the cart ahead of the hero, waiting in the queue
function hidingWave() {
  const game = createPlayingGame();

  game.arena = { left: 0, right: 384 * 3 };
  game.stage.waveIndex = 0;
  game.player.x = 120;
  game.covers = createCovers([{ x: COVER_X, y: 184, halfWidth: 22, height: 40 }]);
  ['assassin', 'knife', 'sling'].forEach((kind, slot) => {
    game.stage.spawnQueue.push({
      kind,
      side: slot % 2 ? 1 : -1,
      delay: 1,
      ambush: 'hide',
      cover: COVER_X,
      tell: TELL,
      slot,
    });
  });

  return game;
}

const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function tickUntil(game, done, limit = 600) {
  for (let i = 0; i < limit && !done(); i++) {
    runTicks(game, 1);
  }

  return done();
}

function walkTo(game, x) {
  game.input.held.right = true;
  tickUntil(game, () => game.player.x >= x);
  game.input.held.right = false;
}

describe('a wave that hides a raider behind a cover', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('hides its first raider behind the cover and walks the rest in', () => {
    const game = hidingWave();
    runTicks(game, 6);

    expect(game.covers[0].hider.kind).toBe('assassin');
    expect(raiders(game).map(({ kind }) => kind)).toEqual(['knife', 'sling']);
    expect(pendingAmbushes(game)).toBe(1);
  });

  it('holds the zone open while he hides, then sends him over the top at the hero who walks up', () => {
    const game = hidingWave();
    runTicks(game, 6);
    raiders(game).forEach((raider) => Object.assign(raider, { hp: 0, removed: true }));
    walkTo(game, COVER_X - HIDE.reach - 4);
    expect(game.covers[0].hider.ready).toBe(0);

    walkTo(game, COVER_X - HIDE.reach);
    expect(tickUntil(game, () => raiders(game).length > 0, HIDE.ready + 1)).toBe(true);
    const [lurker] = raiders(game);
    expect(lurker).toMatchObject({ kind: 'assassin', state: 'air', dropping: true });
    expect(lurker.vx).toBeLessThan(0);
    expect(tickUntil(game, () => lurker.move?.name === 'Drop Slam', 120)).toBe(true);
    expect(lurker.x).toBeLessThan(COVER_X);
    expect(lurker.dropping).toBe(false);
  });

  it('comes out dazed and knocked down when the hero strikes his cover first', () => {
    const game = hidingWave();
    runTicks(game, 6);
    Object.assign(game.covers[0], { x: game.player.x + 40 });
    game.player.facing = 1;
    tap(game, 'light');
    const struck = tickUntil(game, () => !game.covers[0].hider, HIDE.ready - 2);

    expect(struck).toBe(true);
    expect(game.covers[0].leaper).toBe(null);
    const lurker = raiders(game).find(({ kind }) => kind === 'assassin');
    expect(lurker.state).toBe('juggle');
    expect(tickUntil(game, () => lurker.state === 'down', 120)).toBe(true);
  });
});
