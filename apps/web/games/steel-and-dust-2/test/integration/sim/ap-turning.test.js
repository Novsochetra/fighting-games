import { afterEach, expect, it } from 'vitest';
import { isOutOfReach } from '../../../src/sim/combat/boxes.js';
import { SANCTUARY, apCourt } from '../../support/ap-court.js';
import { createApHero } from '../../support/ap-hero.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const LONG = 60 * 60;

const originalRandom = Math.random;
let leave = () => {};
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

const isSeen = (boss) => Boolean(boss) && !isOutOfReach(boss);

// where her hair had got to, if she was seen to turn round in the tick that `play` plays
function turnIn(game, play) {
  const wasSeen = isSeen(game.boss);
  const facing = game.boss?.facing;
  const level = game.boss?.ai.hair?.level ?? 0;
  play();

  const { boss } = game;
  const turned = wasSeen && isSeen(boss) && boss.facing !== facing;

  return turned ? { level, id: boss.move?.id ?? boss.state } : null;
}

function turnsOf(seed) {
  Math.random = seededRandom(seed);
  const setting = apCourt({ at: 100, court: SANCTUARY });
  ({ leave } = setting);
  const { game, zone } = setting;
  const hand = createApHero(game, zone, {});
  const play = () => {
    hand();
    runTicks(game, 1);
  };

  const turns = [];
  for (let tick = 0; tick < LONG; tick++) {
    turns.push(turnIn(game, play));
    game.player.hp = game.player.maxHp;
    if (game.boss) {
      game.boss.hp = Math.max(game.boss.hp, game.boss.maxHp * 0.3);
    }
  }

  leave();

  return turns.filter(Boolean);
}

// she was mirrored in one tick with her hair still streaming, after every swoop
it('turns round only when her hair hangs', () => {
  const turns = [1, 2, 3].flatMap(turnsOf);
  expect(turns.length).toBeGreaterThan(20);
  expect(turns.filter(({ level }) => level > 0)).toEqual([]);
});
