import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isLandingTaken } from '../../../src/sim/brains/enemy/landing-spot.js';
import { isBarred, paceBehind } from '../../../src/sim/brains/enemy/in-his-way.js';
import { thinkEnemy } from '../../../src/sim/brains/enemy/think-enemy.js';
import { maybeTakeTurn } from '../../../src/sim/brains/enemy/pass-turn.js';
import { giveBreath } from '../../../src/sim/breath.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { createFighter } from '../../../src/sim/fighters/create-fighter.js';
import { gapOfFriends, separateFighters } from '../../../src/sim/fighters/separate.js';
import { followFloor } from '../../../src/sim/fighters/terrain-motion.js';
import { takeToken } from '../../../src/sim/fighters/tokens.js';
import { createPlayingGame } from '../../support/test-game.js';

const APART = MISSIONS.findIndex((mission) => mission.raidersApart);
const OTHER = MISSIONS.findIndex((mission) => !mission.raidersApart);
const TREAD = 120;

function pairOn(missionIndex, [firstX, secondX], kinds = ['runner', 'runner']) {
  const game = createPlayingGame();
  const men = [firstX, secondX].map((x, i) =>
    Object.assign(createFighter('enemy', kinds[i], x, GROUND_Y), {
      state: 'walk',
      walkDirection: 1,
      facing: -1,
    }),
  );
  Object.assign(game, { missionIndex, fighters: [game.player, ...men] });

  return { game, men };
}

// how many of these ticks two who set off together, their clocks `apart` ticks from one another, tread as one
function ticksInStep(missionIndex, apart) {
  const { game, men } = pairOn(missionIndex, [300, 340]);
  men.forEach((man, i) => {
    man.animTime = 7 + i * apart;
    giveBreath(game, man);
  });

  const isInStep = () => {
    const [first, second] = men.map((man) => {
      man.animTime++;

      return enemyAnimation(man, ENEMY_SPRITES[man.def.sprite])[1];
    });

    return first === second;
  };

  return Array.from({ length: TREAD }, isInStep).filter(Boolean).length;
}

describe('raiders on a road where they keep apart', () => {
  it('do not tread as one, though they set off together', () => {
    expect(ticksInStep(OTHER, 21)).toBe(TREAD);
    expect(ticksInStep(APART, 21)).toBeLessThan(TREAD / 3);
  });

  it('come on no quicker than the man close before them', () => {
    const paces = (missionIndex, places) => {
      const { game, men } = pairOn(missionIndex, places);

      return men.map((man) => paceBehind(game, man));
    };

    expect(paces(APART, [300, 320])).toEqual([1, 0.5]);
    expect(paces(APART, [300, 360])).toEqual([1, 1]);
    expect(paces(OTHER, [300, 320])).toEqual([1, 1]);
  });

  it('leave the turn to one who stands before them and is as ready, rather than walk through him', () => {
    const takesIt = (missionIndex, cooldown) => {
      const { game, men } = pairOn(missionIndex, [300, 330]);
      const [front, behind] = men;
      Object.assign(game, { attackTokens: 1 });
      front.ai.cooldown = cooldown;
      behind.ai.cooldown = 0;
      for (let i = 0; i < 400 && game.attackTokens > 0; i++) {
        maybeTakeTurn(game, behind, false);
      }

      return men.map(({ hasToken }) => Boolean(hasToken));
    };

    expect(takesIt(APART, 0)).toEqual([true, false]);
    expect(takesIt(APART, 60)).toEqual([false, true]);
    expect(takesIt(OTHER, 0)).toEqual([false, true]);
  });

  it('do not pass one another on the narrow stage of a cart, and do on the road', () => {
    const { game, men } = pairOn(APART, [300, 330]);
    expect(men.map((man) => isBarred(game, man))).toEqual([false, false]);

    game.boats = [{ x: 280, y: GROUND_Y, width: 76, raiders: men }];
    expect(men.map((man) => isBarred(game, man))).toEqual([false, true]);
  });

  it('leap onto no deck where another stands, but for one whose turn it is', () => {
    const { game, men } = pairOn(APART, [300, 420]);
    const [stands, leaps] = men;

    expect(isLandingTaken(game, leaps, stands.x + 12)).toBe(true);
    expect(isLandingTaken(game, leaps, stands.x + 60)).toBe(false);
    leaps.hasToken = true;
    expect(isLandingTaken(game, leaps, stands.x + 12)).toBe(false);
  });

  it('come down beside nobody on a cart, whoever has the turn', () => {
    const { game, men } = pairOn(APART, [300, 420]);
    const [stands, leaps] = men;
    leaps.hasToken = true;
    game.terrain = {
      heights: Array(700).fill(GROUND_Y),
      platforms: [{ x: 280, y: GROUND_Y, width: 76, raiders: [stands] }],
    };

    expect(isLandingTaken(game, leaps, stands.x + 12)).toBe(true);
    expect(isLandingTaken(game, leaps, stands.x + 60)).toBe(false);
  });

  it('strike from the front of a cart alone, and soon hand the turn on to him who stands there', () => {
    const { game, men } = pairOn(APART, [300, 325]);
    const [front, behind] = men;
    Object.assign(game.player, { x: 264, y: GROUND_Y });
    game.boats = [{ x: 280, y: GROUND_Y, width: 76, raiders: men }];
    Object.assign(front, { state: 'idle' });
    behind.ai.cooldown = 0;
    takeToken(game, behind);
    let ticks = 0;
    for (; behind.hasToken && ticks < 200; ticks++) {
      Object.assign(behind, { x: 325, state: 'idle' });
      thinkEnemy(game, behind);
      expect(behind.state).not.toBe('attack');
    }

    expect(ticks).toBeLessThan(40);
  });

  it('are not drawn in one body: half a man is clear within half a second, though he behind presses on', () => {
    const apartAfter = (missionIndex, states, kinds) => {
      const { game, men } = pairOn(missionIndex, [300, 312], kinds);
      men.forEach((man, i) => Object.assign(man, { state: states[i] }));
      for (let i = 0; i < 30; i++) {
        men
          .filter(({ state }) => state === 'walk')
          .forEach((man) => (man.x -= man === men[1] ? 0.75 : 0.1));
        separateFighters(men, game.terrain, MISSIONS[missionIndex]);
      }

      return Math.abs(men[1].x - men[0].x);
    };

    for (const states of [
      ['walk', 'walk'],
      ['idle', 'walk'],
      ['attack', 'hurt'],
    ]) {
      expect(apartAfter(APART, states)).toBeGreaterThanOrEqual(22);
      expect(apartAfter(APART, states, ['shield', 'runner'])).toBeGreaterThanOrEqual(24);
    }
  });

  it('do not wade through one who stands before them with a turn of his own', () => {
    const { game, men } = pairOn(APART, [300, 318]);
    const [front, behind] = men;
    men.forEach((man) => Object.assign(man, { hasToken: true }));
    const gaps = Array.from({ length: 80 }, (_, i) => {
      front.state = i % 8 < 4 ? 'idle' : 'walk';
      behind.x -= 0.55;
      separateFighters(men, game.terrain, MISSIONS[APART]);

      return behind.x - front.x;
    });

    expect(Math.min(...gaps)).toBeGreaterThan(16);
  });

  it('part where one of them has a wall at his back: the other makes the room', () => {
    const { game, men } = pairOn(APART, [320, 318]);
    const [walled, other] = men;
    const wallAt = 324;
    game.terrain = {
      heights: Array.from({ length: 700 }, (_, x) => (x < wallAt ? GROUND_Y : GROUND_Y - 60)),
      platforms: [],
    };
    Object.assign(walled, { state: 'walk', walkDirection: -1 });
    Object.assign(other, { state: 'attack', hasToken: true });
    for (let i = 0; i < 30; i++) {
      separateFighters(men, game.terrain, MISSIONS[APART]);
    }

    expect(walled.x).toBeLessThan(wallAt);
    expect(walled.x - other.x).toBeGreaterThan(20);
  });

  it('come in on the ground at the edge of the screen, whatever rises beyond it', () => {
    const footOf = (missionIndex) => {
      const { game, men } = pairOn(missionIndex, [390, 420]);
      const [comesIn] = men;
      game.camera.x = 0;
      game.arena = { left: 0, right: 384 };
      game.terrain = {
        heights: Array.from({ length: 700 }, (_, x) => (x < 384 ? GROUND_Y : GROUND_Y - 136)),
        platforms: [],
      };
      comesIn.entering = true;
      arenaBounds(game, comesIn);
      followFloor(game.terrain, comesIn);

      return comesIn.y;
    };

    expect(footOf(APART)).toBe(GROUND_Y);
    expect(footOf(OTHER)).toBe(GROUND_Y - 136);
  });

  it('step clear of one who lies there, and he is not shoved', () => {
    const { game, men } = pairOn(APART, [300, 304]);
    const [lies, stands] = men;
    lies.state = 'down';
    stands.state = 'idle';
    for (let i = 0; i < 30; i++) {
      separateFighters(men, game.terrain, MISSIONS[APART]);
    }

    expect(lies.x).toBe(300);
    expect(stands.x - lies.x).toBeGreaterThan(18);
  });

  it('leave as much room for one bigger than the rest as for any other, and more', () => {
    const { men } = pairOn(APART, [300, 340], ['shield', 'runner']);
    const [bulwark, runner] = men;
    const road = MISSIONS[APART];

    expect(gapOfFriends(runner, runner, road)).toBeGreaterThanOrEqual(36);
    expect(gapOfFriends(bulwark, runner, road)).toBeGreaterThan(gapOfFriends(runner, runner, road));
  });
});
