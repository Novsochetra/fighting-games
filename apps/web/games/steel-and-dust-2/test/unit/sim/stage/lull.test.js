import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { endLull } from '../../../../src/sim/stage/lull.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

const ROAD = MISSIONS.findIndex(({ lullEnds }) => lullEnds);
const OTHER = MISSIONS.findIndex(({ lullEnds }) => !lullEnds);
const { lullEnds } = MISSIONS[ROAD];

function standOff(kinds, missionIndex = ROAD) {
  const game = createPlayingGame();
  Object.assign(game, { missionIndex, gateRun: null, boss: null });
  game.camera.x = 0;
  Object.assign(game, { arena: { left: 0, right: 800 }, fighters: [game.player] });
  game.player.x = 100;
  const men = kinds.map((kind, i) => spawnRaiderAt(game, kind, { x: 180 + i * 45, y: GROUND_Y }));
  men.forEach((man) => Object.assign(man.ai, { cooldown: 500 }));

  return { game, men };
}

function wait(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    endLull(game);
  }
}

describe('a lull in a fight', () => {
  it('ends with the nearest coming at the hero, and the others hopping where they stand', () => {
    const { game, men } = standOff(['runner', 'knife', 'grunt']);
    wait(game, lullEnds - 1);
    expect(men.some(({ hasToken }) => hasToken)).toBe(false);

    wait(game, 1);
    expect(men.map(({ hasToken }) => Boolean(hasToken))).toEqual([true, false, false]);
    expect(men[0].ai.cooldown).toBe(0);
    expect(men.map(({ airborne }) => airborne)).toEqual([false, true, true]);
    expect(men[1].vx).toBe(0);
  });

  it('gives him the turn of another who has not used it', () => {
    const { game, men } = standOff(['runner', 'knife', 'grunt']);
    Object.assign(game, { attackTokens: 0 });
    Object.assign(men[2], { hasToken: true });
    wait(game, lullEnds);

    expect(men.map(({ hasToken }) => Boolean(hasToken))).toEqual([true, false, false]);
  });

  it('is none while blows fall, or with nobody in sight', () => {
    const { game, men } = standOff(['runner']);
    for (let i = 0; i < lullEnds * 2; i++) {
      men[0].hitstop = i % 100 === 0 ? 3 : 0;
      endLull(game);
    }

    expect(men[0].hasToken).toBeFalsy();
    men[0].x = 700;
    wait(game, lullEnds * 2);
    expect(men[0].hasToken).toBeFalsy();
  });

  it('lasts as long as it likes on every other road', () => {
    const { game, men } = standOff(['runner', 'knife'], OTHER);
    wait(game, lullEnds * 3);

    expect(men.some(({ hasToken, airborne }) => hasToken || airborne)).toBe(false);
  });
});
