import { describe, expect, it } from 'vitest';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { currentZone, missionOf } from '../../../src/sim/stage/mission.js';
import { GROUND_OF_HIS, onCrown, wakeOnTheCrown } from '../../support/prism-hunter-crown.js';
import { runUntil } from '../../support/prism-hunter-duel.js';
import { stand } from '../../support/ride-game.js';

const LONGEST = 4000;

function fellHunter({ hero, partner = null }) {
  const game = wakeOnTheCrown({ partner });
  stand(game, game.player, onCrown(hero));
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);

  return game;
}

describe('a road that goes on past its boss', () => {
  it('holds the heroes on his ground till he has been seen to fall, then lets them walk on', () => {
    const game = fellHunter({ hero: 700 });
    const { right } = currentZone(game);
    runUntil(game, () => game.boss.yielding.phase === 'rest', LONGEST);
    expect(game.arena.right).toBe(onCrown(GROUND_OF_HIS.right));

    runUntil(game, () => game.arena.right === right, LONGEST);
    expect(game.arena.left).toBe(onCrown(GROUND_OF_HIS.left));
    expect(game.goArrowTime).toBeGreaterThan(0);
    expect(game.clearTime).toBe(0);
  });

  it.each([
    [530, null],
    [880, null],
    [700, 'ember'],
  ])('takes one who stays at %i up to the gate and through it (partner: %s)', (hero, partner) => {
    const game = fellHunter({ hero, partner });
    runUntil(game, () => game.boss.yielding.phase === 'rest', LONGEST);
    const { x: fellAt } = game.boss;
    runUntil(game, () => game.gateRun?.phase === 'gone', LONGEST);
    expect(game.boss.x).toBe(fellAt);
    const { left, right } = missionOf(game).wayOut.doorway;
    expect(game.player.x).toBeGreaterThan(left);
    expect(game.player.x).toBeLessThan(right);
    expect(game.camera.x).toBeGreaterThan(onCrown(840));
  });
});
