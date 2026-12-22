import { describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { createCovers, hideBehind } from '../../../src/sim/hazards/covers.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

// Bug: a raider hiding behind a cover leapt out the tick a hero came within reach of the cover's
// sides, further off than any blow reaches, so the hero who read the tell could never strike the
// cover first and knock him out dazed. Now he gathers himself first, and a hero who keeps walking
// up at the tell and swings lands the blow on the cover in time
const COVER_X = 400;

function heroAtTheTell() {
  const game = createPlayingGame({ io: { sfx: () => {} } });

  game.arena = { left: 0, right: 384 * 3 };
  game.player.x = COVER_X - HIDE.reach - 30;
  game.covers = createCovers([{ x: COVER_X, y: 184, halfWidth: 22, height: 40 }]);
  hideBehind(game, { kind: 'assassin', cover: COVER_X, tell: null });

  return game;
}

describe('a hero who walks up to a tell and strikes the cover', () => {
  it('knocks the raider out of hiding dazed before he can leap', () => {
    const game = heroAtTheTell();
    const [cover] = game.covers;

    game.input.held.right = true;
    for (let i = 0; i < 200 && !cover.hider.ready; i++) {
      runTicks(game, 1);
    }

    for (let i = 0; i < 200 && game.player.x < COVER_X - 44; i++) {
      runTicks(game, 1);
    }

    game.input.held.right = false;
    tap(game, 'light');
    for (let i = 0; i < 20 && cover.hider; i++) {
      runTicks(game, 1);
    }

    const lurker = game.fighters.find((fighter) => fighter.kind === 'assassin');
    expect(lurker.state).toBe('juggle');
    expect(cover.leaper).toBe(null);
  });
});
