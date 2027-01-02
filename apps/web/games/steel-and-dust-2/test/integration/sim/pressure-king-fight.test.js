import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRESSURE_KING_KIT } from '../../../src/data/enemies/boss-kits/pressure-king.js';
import { END, FLOOD } from '../../../src/data/enemies/pressure-king-beats.js';
import { ledgesOf } from '../../../src/sim/bosses/pressure-king/place.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { playBySigns } from '../../support/pressure-king-bot.js';
import {
  at,
  duelWithPressureKing,
  heal,
  playMove,
  runUntil,
  WIDE,
} from '../../support/pressure-king-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONGEST_FIGHT = 60 * 300;
const ENDS_WITHIN = 2400;

function beat(game) {
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);
}

describe('the whole fight with the Pressure King', () => {
  beforeEach(() => {
    Math.random = seededRandom(77);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is won by a player who goes by the signs, on one life, and shows all he does', () => {
    const game = duelWithPressureKing();
    const { boss, player } = game;
    const seen = new Set();
    let ticks = 0;
    for (; boss.state !== 'ko' && ticks < LONGEST_FIGHT; ticks++) {
      playBySigns(game, ticks);
      runTicks(game, 1);
      seen.add(boss.move?.id);
    }

    expect(boss.state).toBe('ko');
    expect(player.hp).toBeGreaterThan(0);
    expect(ticks).toBeGreaterThan(60 * 45);
    const { skills, phaseTwo, ultimate } = PRESSURE_KING_KIT;
    for (const move of [...skills.map((one) => one.move), phaseTwo.opener, ultimate.move]) {
      expect(seen.has(move), move).toBe(true);
    }
  });

  it('is lost by one who stands still', () => {
    const game = duelWithPressureKing();
    const { player, boss } = game;
    runUntil(game, () => player.state === 'ko', LONGEST_FIGHT);
    expect(boss.hp).toBe(boss.maxHp);
  });

  it.each([0, 1])('is lost by one who never leaves a ledge (%i)', (side) => {
    const game = duelWithPressureKing();
    const { player, boss } = game;
    const ledge = ledgesOf(game, boss.duel)[side];
    runUntil(
      game,
      () => {
        if (player.state === 'idle') {
          Object.assign(player, { x: ledge.x + ledge.width / 2, y: ledge.y });
        }

        return player.state === 'ko';
      },
      LONGEST_FIGHT / 3,
    );
  });

  it('calls no raiders', () => {
    const game = duelWithPressureKing();
    for (let i = 0; i < 1300; i++) {
      runTicks(game, 1);
      heal(game);
      expect(game.fighters.filter(({ side }) => side === 'enemy')).toEqual([game.boss]);
    }
  });
});

describe('the end of the Pressure King', () => {
  it('is to sit down dark, while his pilot gets away, then the loot', () => {
    const game = duelWithPressureKing();
    const { boss } = game;
    beat(game);
    const words = new Set();
    let inBubble = 0;
    runUntil(game, () => {
      words.add(game.banner?.text);
      inBubble += boss.duel.pilot?.isInBubble ? 1 : 0;

      return boss.yielding.phase === 'rest';
    });

    expect(words).toContain('The King is out of steam');
    expect(inBubble).toBe(END.away - END.bubble);
    expect(boss.duel).toMatchObject({ pose: ['ko', 1], lamps: 'none', pilot: null });
    expect(boss.removed).toBeFalsy();
  });

  it('lets go of the flood and of all that is in the air', () => {
    const game = duelWithPressureKing();
    playMove(game, 'kingFlood', { ticks: FLOOD.strikes[0] + 20, hero: 192 });
    beat(game);
    heal(game);
    const isLeft = () => game.projectiles.some(({ side }) => side === 'enemy');
    const ticks = runUntil(game, () => !isLeft());
    expect(ticks).toBeLessThan(FLOOD.strikes[1] - FLOOD.strikes[0]);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each([12, 92, 192, 292, WIDE - 12])('ends the mission with the hero at %i', (x) => {
    const game = duelWithPressureKing();
    stand(game, game.player, at(x));
    beat(game);
    const ticks = runUntil(game, () => game.clearTime > 0, ENDS_WITHIN);
    expect(ticks).toBeGreaterThan(END.loot);
  });
});
