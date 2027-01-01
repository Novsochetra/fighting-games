import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../src/data/enemies/atlas/index.js';
import { SIGNAL_TYRANT_KIT } from '../../../src/data/enemies/boss-kits/signal-tyrant.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { SIGNAL_TYRANT_MOVES } from '../../../src/data/enemies/moves/signal-tyrant-moves.js';
import {
  CROWN,
  FULL,
  LEAP,
  LEAP_AT,
  RAKE,
  RAKE_AT,
  REST,
  SKY,
  THREAD,
} from '../../../src/data/enemies/signal-tyrant-beats.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const LEAST_SIGN = 30;
const HALF_OF_A_HERO = 6;
const HERO_WALKS = 1.4;
const POSES = {
  ...{ idle: 2, walk: 4, shot: 2, rake: 4, leap: 4 },
  ...{ signal: 3, rest: 2, hurt: 1, ko: 2 },
};
const { swaps, opener } = SIGNAL_TYRANT_KIT.phaseTwo;
const skills = SIGNAL_TYRANT_KIT.skills.map(({ move }) => move);

describe('the moves of the Signal Tyrant', () => {
  it('show a sign of half a second and more before anything can hurt', () => {
    const { ultimate } = SIGNAL_TYRANT_KIT;
    for (const name of [...skills, ...Object.values(swaps), ultimate.move]) {
      expect(SIGNAL_TYRANT_MOVES[name].startup, name).toBeGreaterThanOrEqual(LEAST_SIGN);
    }

    for (const warn of [SKY.warn, FULL.warn, CROWN.floods - CROWN.climbs]) {
      expect(warn).toBeGreaterThanOrEqual(LEAST_SIGN);
    }
  });

  it('leave time to step off a mark once it stands still, and a pause after each blow', () => {
    const wayOff = ({ half }) => half + HALF_OF_A_HERO;
    expect((LEAP.lands - LEAP.lock) * HERO_WALKS).toBeGreaterThanOrEqual(wayOff(LEAP_AT));
    expect((RAKE.lands - RAKE.lock) * HERO_WALKS).toBeGreaterThanOrEqual(wayOff(RAKE_AT));
    for (const { lands, over } of [RAKE, LEAP]) {
      expect(over - lands).toBeGreaterThanOrEqual(30);
    }
  });

  it('give time to run to the knot before the first ring, and to jump one ring at a time', () => {
    expect(THREAD.rings[0] - THREAD.joins).toBeGreaterThanOrEqual(40);
    THREAD.rings.slice(1).forEach((ring, i) => {
      expect(ring - THREAD.rings[i]).toBeGreaterThanOrEqual(LEAST_SIGN);
    });
  });

  it('never strike by themselves, and none of them can be thrown out of its course', () => {
    for (const [name, move] of Object.entries(SIGNAL_TYRANT_MOVES)) {
      expect(move, name).toMatchObject({ damage: 0, hitbox: null, armor: true });
      const lasts = Math.max(...move.acts.map(({ at = 0, over }) => at + over));
      expect(moveLength(move), name).toBeGreaterThan(lasts);
    }
  });

  it('are all in his kit, each reached from another', () => {
    const { greeting, waits, rest, ultimate } = SIGNAL_TYRANT_KIT;
    const named = [
      greeting,
      waits,
      rest,
      opener,
      ultimate.move,
      ...skills,
      ...Object.values(swaps),
    ];
    expect([...named, 'tyrantStruck', 'tyrantSlips'].sort()).toEqual(
      Object.keys(SIGNAL_TYRANT_MOVES).sort(),
    );
    named.forEach((name) => expect(ENEMY_MOVES[name], name).toBe(SIGNAL_TYRANT_MOVES[name]));
  });

  it('leave him open for a second and a half and more after three of them', () => {
    expect(REST.wakes - REST.sinks).toBeGreaterThanOrEqual(90);
  });
});

describe('the Signal Tyrant', () => {
  it('has every pose on his sheet, in the packed one too', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.tyrant.sprite];
    for (const [strip, frames] of Object.entries(POSES)) {
      expect(strips[strip]?.frames, strip).toBe(frames);
    }

    expect(ENEMY_ATLAS.tyrant).toBeTruthy();
  });

  it('comes to the old platform once its raiders are down, on a screen that holds the heroes', () => {
    const mission = MISSIONS.find(({ theme }) => theme === 'banteaySreiDawn');
    const platform = mission.zones[mission.zones.length - 1];
    expect(mission.boss).toBe('tyrant');
    expect(platform.boss).toBe('tyrant');
    expect(platform.waves).toHaveLength(4);
    expect(platform.waves[2].lock).toBe(true);
    expect(platform.waves[3]).toMatchObject({ kinds: ['tyrant'], alone: true, lock: true });
    expect(ENEMY_TYPES.tyrant).toMatchObject({ name: 'Signal Tyrant', fightsAlone: true });
  });

  it('has his shot, what is left of it, his waves and the knot among the effects', () => {
    expect(FX_SPRITES).toMatchObject({
      tyrantBolt: { frames: 4 },
      tyrantBurst: { frames: 4 },
      tyrantWave: { frames: 4 },
      tyrantKnot: { frames: 3 },
    });
  });
});
