import { describe, expect, it } from 'vitest';
import {
  CLIMB_TICKS,
  STONE_LASTS,
  acrossFlood,
  climbAt,
  isInGold,
  yieldingFrame,
} from '../../../src/sim/bosses/yield-frames.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { isYielding, startYielding } from '../../../src/sim/bosses/yield.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const PEDESTAL = { x: 200, row: 100, foot: 140 };
const { strips } = ENEMY_SPRITES.yeak;

describe('the climb onto his pedestal', () => {
  it('starts out of sight under the water and never sinks back', () => {
    const heights = Array.from({ length: CLIMB_TICKS + 1 }, (_, time) => climbAt(time).under);

    expect(PEDESTAL.row + heights[0] - 94).toBeGreaterThanOrEqual(PEDESTAL.foot - 4);
    expect(heights).toEqual([...heights].sort((first, second) => second - first));
    expect(heights.at(-1)).toBe(0);
    expect(climbAt(CLIMB_TICKS).aside).toBe(0);
  });

  it('sets a foot on it twice', () => {
    const steps = Array.from({ length: CLIMB_TICKS }, (_, time) => climbAt(time).steps);

    expect(steps.filter(Boolean)).toHaveLength(2);
  });
});

describe('the gold he climbs in', () => {
  const inGold = (time) => isInGold({ phase: 'climb', time });

  it('hides him from the water up to the cap, where he then stands in his own colours', () => {
    const climbing = Array.from({ length: CLIMB_TICKS }, (_, time) => time).filter(
      (time) => climbAt(time).under > 0,
    );
    const own = ['climb', strips.climb.frames - 1];

    expect(climbing.every(inGold)).toBe(true);
    expect(inGold(CLIMB_TICKS - 1)).toBe(false);
    expect(yieldingFrame({ phase: 'climb', time: CLIMB_TICKS - 1 })).toEqual(own);
    expect(climbing.map((time) => yieldingFrame({ phase: 'climb', time }))).not.toContainEqual(own);
  });

  it('is on him only as he climbs', () => {
    expect(isInGold({ phase: 'wade', time: 1 })).toBe(false);
    expect(isInGold({ phase: 'stone', time: 1 })).toBe(false);
  });
});

describe('where he is drawn once he yields', () => {
  it('is at the causeway until he has gone under, then across the flood', () => {
    for (const phase of ['bow', 'wade', 'sink']) {
      expect(acrossFlood({ phase, time: 5 }, PEDESTAL), phase).toBeNull();
    }

    expect(acrossFlood({ phase: 'climb', time: 0 }, PEDESTAL)).toMatchObject({
      facing: 1,
      line: PEDESTAL.foot,
    });
  });

  it('is on the cap and turned to his twin as he turns to stone', () => {
    for (const phase of ['stone', 'rest']) {
      expect(acrossFlood({ phase, time: 3 }, PEDESTAL)).toEqual({
        x: PEDESTAL.x,
        y: PEDESTAL.row,
        facing: 1,
        line: null,
      });
    }
  });
});

describe('the frames of his yielding', () => {
  it('all exist on his sheet, whatever the tick', () => {
    for (const phase of ['bow', 'wade', 'sink', 'climb', 'stone', 'rest']) {
      for (let time = 0; time < 260; time++) {
        const [strip, frame] = yieldingFrame({ phase, time });
        expect(frame, `${phase} ${time}`).toBeGreaterThanOrEqual(0);
        expect(frame, `${phase} ${time}`).toBeLessThan(strips[strip].frames);
      }
    }
  });

  it('end on the stone he stays', () => {
    const last = ['stone', strips.stone.frames - 1];

    expect(yieldingFrame({ phase: 'stone', time: STONE_LASTS })).toEqual(last);
    expect(yieldingFrame({ phase: 'rest', time: 0 })).toEqual(last);
  });
});

describe('a boss who yields', () => {
  function beatenGame() {
    const { game, sounds } = createLootGame();
    const boss = spawnEnemy(game, 'khan', game.player.x + 90);
    boss.def = { ...boss.def, yields: { banner: 'The guardian yields' } };
    game.boss = boss;
    knockOut(game, boss, 1);

    return { game, boss, sounds };
  }

  it('stands where he is, thrown by nothing, and nothing bursts off him', () => {
    const { game, boss, sounds } = beatenGame();

    expect(boss).toMatchObject({ state: 'ko', airborne: false, vx: 0, vy: 0 });
    expect(boss.yielding).toMatchObject({ phase: 'bow', time: 0 });
    expect(game.effects.filter(({ kind }) => kind === 'ring')).toEqual([]);
    expect(soundKeys(sounds)).toContain('ko');
  });

  it('ends the fight all the same, under a banner of his own', () => {
    const { game } = beatenGame();

    expect(game.lootTime).toBe(1);
    expect(game.banner).toMatchObject({ text: 'The guardian yields', sub: 'Grab the loot' });
  });
});

describe('isYielding', () => {
  it('holds until he rests, and for no other boss', () => {
    expect(isYielding({ boss: { yielding: { phase: 'climb' } } })).toBe(true);
    expect(isYielding({ boss: { yielding: { phase: 'rest' } } })).toBe(false);
    expect(isYielding({ boss: {} })).toBe(false);
    expect(isYielding({ boss: null })).toBe(false);
  });

  it('holds on for as long as one is to be looked at once he is stone (`still`)', () => {
    const def = { yields: { still: 180 } };

    expect(isYielding({ boss: { def, yielding: { phase: 'rest', time: 179 } } })).toBe(true);
    expect(isYielding({ boss: { def, yielding: { phase: 'rest', time: 180 } } })).toBe(false);
  });
});

describe('a boss with an end of his own (`ends`)', () => {
  it('goes through its phases and wears its frames, not the wader’s', () => {
    const { krut } = ENEMY_TYPES;
    const boss = { def: krut };
    startYielding(boss);

    expect(boss.yielding).toMatchObject({ phase: 'start', time: 0, ends: 'krut' });
    const [strip, frame] = yieldingFrame({ ...boss.yielding, phase: 'rest' });
    expect(ENEMY_SPRITES.krut.strips[strip].frames).toBeGreaterThan(frame);
    expect(strip).not.toBe('stone');
  });
});
