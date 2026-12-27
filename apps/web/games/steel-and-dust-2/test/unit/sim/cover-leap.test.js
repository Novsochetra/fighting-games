import { describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { createCovers, hideBehind, updateCovers } from '../../../src/sim/hazards/covers.js';
import { createPlayingGame } from '../../support/test-game.js';

const TELL = { sprite: 'tuft', burst: 'grit' };

function leaptFrom(own) {
  const game = createPlayingGame();
  game.arena = { left: 0, right: 384 * 3 };
  game.stage.waveIndex = 0;
  game.player.x = 290;
  game.covers = createCovers([{ x: 300, y: 184, halfWidth: 20, height: 40, ...own }]);
  hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
  for (let tick = 0; tick < HIDE.ready; tick++) {
    updateCovers(game);
  }

  return game;
}

const lowestOf = ({ particles }) => Math.max(...particles.map(({ y }) => y));

describe('the grit a raider throws up as he leaps from a cover', () => {
  it('comes off its top, and off the top of a load piled higher than a blow lands', () => {
    expect(lowestOf(leaptFrom({}))).toBe(184 - 40);
    expect(lowestOf(leaptFrom({ crest: 80 }))).toBe(184 - 80);
  });

  it('is all that load changes: he leaps as he does from any other', () => {
    const [plain, piled] = [{}, { crest: 80 }].map((own) => leaptFrom(own).covers[0].leaper);

    expect([piled.x, piled.y, piled.vx, piled.vy]).toEqual([plain.x, plain.y, plain.vx, plain.vy]);
  });
});
