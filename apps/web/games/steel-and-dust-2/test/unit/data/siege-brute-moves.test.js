import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../src/data/enemies/atlas/index.js';
import { SIEGE_BRUTE_KIT } from '../../../src/data/enemies/boss-kits/siege-brute.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { SIEGE_BRUTE_MOVES } from '../../../src/data/enemies/moves/siege-brute-moves.js';
import {
  BOMB_AT,
  CRUSH,
  CRUSH_AT,
  GUN,
  HAMMER,
  HAMMER_AT,
  LONG_GUN,
  REST,
  SPENT,
} from '../../../src/data/enemies/siege-brute-beats.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const LEAST_SIGN = 30;
const HALF_OF_A_HERO = 6;
const HERO_WALKS = 1.4;
const POSES = {
  ...{ idle: 2, walk: 4, fist: 2, swing: 4, stride: 2, gun: 2, ram: 2 },
  ...{ tank: 1, fall: 1, hot: 1, hurt: 1, ko: 2 },
};
const { swaps, opener } = SIEGE_BRUTE_KIT.phaseTwo;
const skills = SIEGE_BRUTE_KIT.skills.map(({ move }) => move);

describe('the moves of the Siege Brute', () => {
  it('show a sign of half a second and more before anything can hurt', () => {
    const { ultimate } = SIEGE_BRUTE_KIT;
    for (const name of [...skills, ...Object.values(swaps), ultimate.move]) {
      expect(SIEGE_BRUTE_MOVES[name].startup, name).toBeGreaterThanOrEqual(LEAST_SIGN);
    }

    expect(BOMB_AT.warn).toBeGreaterThanOrEqual(LEAST_SIGN);
  });

  it('leave time to step off a mark once it stands still, and a pause after each blow', () => {
    const wayOff = ({ half }) => half + HALF_OF_A_HERO;
    expect((CRUSH.lands - CRUSH.lock) * HERO_WALKS).toBeGreaterThanOrEqual(wayOff(CRUSH_AT));
    expect((HAMMER.lands - HAMMER.lock) * HERO_WALKS).toBeGreaterThanOrEqual(wayOff(HAMMER_AT));
    for (const { lands, over } of [HAMMER, CRUSH]) {
      expect(over - lands).toBeGreaterThanOrEqual(LEAST_SIGN);
    }
  });

  it('give time to land from one jump before the next burst of his gun', () => {
    for (const { bursts } of [GUN, LONG_GUN]) {
      bursts.slice(1).forEach((burst, i) => expect(burst - bursts[i]).toBeGreaterThanOrEqual(44));
    }
  });

  it('leave room for a hero between two bombs', () => {
    const room = BOMB_AT.apart - BOMB_AT.half * 2;
    expect(room).toBeGreaterThanOrEqual(HALF_OF_A_HERO * 4);
  });

  it('never strike by themselves, and none of them can be thrown out of its course', () => {
    for (const [name, move] of Object.entries(SIEGE_BRUTE_MOVES)) {
      expect(move, name).toMatchObject({ damage: 0, hitbox: null, armor: true });
      const lasts = Math.max(...move.acts.map(({ at = 0, over }) => at + over));
      expect(moveLength(move), name).toBeGreaterThan(lasts);
    }
  });

  it('are all in his kit, each reached from another', () => {
    const { greeting, waits, rest, ultimate } = SIEGE_BRUTE_KIT;
    const named = [greeting, waits, rest, opener, ultimate.move];
    const all = [...named, ...skills, ...Object.values(swaps), 'siegeSpent'];
    expect(all.sort()).toEqual(Object.keys(SIEGE_BRUTE_MOVES).sort());
    all.forEach((name) => expect(ENEMY_MOVES[name], name).toBe(SIEGE_BRUTE_MOVES[name]));
  });

  it('leave him open for a second and a half after three of them, and a second after a charge', () => {
    expect(REST.wakes - REST.sinks).toBeGreaterThanOrEqual(90);
    expect(SPENT.wakes - SPENT.sinks).toBeGreaterThanOrEqual(60);
  });
});

describe('the Siege Brute', () => {
  it('has every pose on his sheet, in the packed one too', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.siegeBrute.sprite];
    for (const [strip, frames] of Object.entries(POSES)) {
      expect(strips[strip]?.frames, strip).toBe(frames);
    }

    expect(ENEMY_ATLAS.siegeBrute).toBeTruthy();
  });

  it('waits in the court of the Great Tree, on a screen that holds the heroes', () => {
    const mission = MISSIONS.find(({ theme }) => theme === 'taProhm');
    const court = mission.zones[mission.zones.length - 1];
    expect(mission.boss).toBe('siegeBrute');
    expect(court.boss).toBe('siegeBrute');
    expect(court.waves[court.waves.length - 1]).toMatchObject({
      kinds: ['siegeBrute'],
      lock: true,
    });
    expect(ENEMY_TYPES.siegeBrute).toMatchObject({ name: 'Siege Brute', fightsAlone: true });
  });

  it('has what he fires, throws and breaks among the effects', () => {
    expect(FX_SPRITES).toMatchObject({
      ...{ siegeBullet: { frames: 4 }, siegeFlash: { frames: 4 }, siegeBomb: { frames: 4 } },
      ...{ siegeBlast: { frames: 6 }, siegeWave: { frames: 4 }, siegeSmoke: { frames: 4 } },
      ...{ siegeMark: { frames: 8 }, siegeSmash: { frames: 6 }, siegeTrail: { frames: 4 } },
      ...{ siegeDust: { frames: 5 }, siegeHit: { frames: 4 }, siegeVent: { frames: 5 } },
    });
  });
});
