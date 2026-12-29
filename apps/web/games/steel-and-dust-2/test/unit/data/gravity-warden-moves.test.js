import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../src/data/enemies/atlas/index.js';
import { GRAVITY_WARDEN_KIT } from '../../../src/data/enemies/boss-kits/gravity-warden.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import {
  HAMMER,
  HAMMER_AT,
  PULL,
  REST,
  STRUCK,
  SUN,
  SWEEP,
  TWIN,
  ZERO,
} from '../../../src/data/enemies/gravity-warden-beats.js';
import { GRAVITY_WARDEN_MOVES } from '../../../src/data/enemies/moves/gravity-warden-moves.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const LEAST_SIGN = 30;
const HALF_OF_A_HERO = 6;
const HERO_WALKS = 1.4;
const POSES = {
  ...{ idle: 2, hammer: 4, twin: 4, sweep: 3, throw: 3 },
  ...{ pull: 2, rest: 2, hurt: 1, ko: 3 },
};
const { swaps, opener } = GRAVITY_WARDEN_KIT.phaseTwo;
const skills = GRAVITY_WARDEN_KIT.skills.map(({ move }) => move);

describe('the moves of the Gravity Warden', () => {
  it('show a sign of half a second and more before anything can hurt', () => {
    const { ultimate } = GRAVITY_WARDEN_KIT;
    for (const name of [...skills, ...Object.values(swaps), ultimate.move]) {
      expect(GRAVITY_WARDEN_MOVES[name].startup, name).toBeGreaterThanOrEqual(LEAST_SIGN);
    }

    const [first] = PULL.blinks;
    expect(PULL.bursts - first).toBeGreaterThanOrEqual(LEAST_SIGN);
    expect(ZERO.warn).toBeGreaterThanOrEqual(LEAST_SIGN);
  });

  it('leave time to step off a mark once it stands still, and a pause after each blow', () => {
    const wayOff = HAMMER_AT.half + HALF_OF_A_HERO;
    expect((HAMMER.lands - HAMMER.lock) * HERO_WALKS).toBeGreaterThanOrEqual(wayOff - 1);
    for (const { lands, over } of [HAMMER, TWIN, { lands: SWEEP.ends, over: SWEEP.over }]) {
      expect(over - lands).toBeGreaterThanOrEqual(22);
    }

    expect(SUN.flies).toBeGreaterThan(80);
  });

  it('never strike by themselves, and none of them can be thrown out of its course', () => {
    for (const [name, move] of Object.entries(GRAVITY_WARDEN_MOVES)) {
      expect(move, name).toMatchObject({ damage: 0, hitbox: null, armor: true });
      const lasts = Math.max(...move.acts.map(({ at = 0, over }) => at + over));
      expect(moveLength(move), name).toBeGreaterThan(lasts);
    }
  });

  it('are all in his kit, each reached from another', () => {
    const { greeting, waits, rest, ultimate } = GRAVITY_WARDEN_KIT;
    const named = [
      greeting,
      waits,
      rest,
      opener,
      ultimate.move,
      ...skills,
      ...Object.values(swaps),
    ];
    expect([...named, 'wardenStruck'].sort()).toEqual(Object.keys(GRAVITY_WARDEN_MOVES).sort());
    named.forEach((name) => expect(ENEMY_MOVES[name], name).toBe(GRAVITY_WARDEN_MOVES[name]));
  });

  it('leave him open for longer after his own ball than after three moves', () => {
    expect(REST.wakes - REST.sinks).toBeGreaterThan(80);
    expect(STRUCK.wakes).toBeGreaterThan(REST.wakes);
  });
});

describe('the Gravity Warden', () => {
  it('has every pose on his sheet, in the packed one too', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.warden.sprite];
    for (const [strip, frames] of Object.entries(POSES)) {
      expect(strips[strip]?.frames, strip).toBe(frames);
    }

    expect(ENEMY_ATLAS.warden).toBeTruthy();
  });

  it('is the boss of Phnom Banan, alone in his court', () => {
    const mission = MISSIONS.find(({ theme }) => theme === 'phnomBanan');
    expect(mission.boss).toBe('warden');
    expect(mission.zones[mission.zones.length - 1].boss).toBe('warden');
    expect(ENEMY_TYPES.warden).toMatchObject({ name: 'Gravity Warden', fightsAlone: true });
  });

  it('has his ball, his waves, his stones and his ring among the effects', () => {
    expect(FX_SPRITES).toMatchObject({
      wardenSun: { frames: 4 },
      wardenWave: { frames: 4 },
      wardenRing: { frames: 6 },
      wardenStone: { frames: 5 },
    });
  });
});
