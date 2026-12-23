import { describe, expect, it } from 'vitest';
import {
  clipsFor,
  createWatch,
  eventsOf,
  isStruck,
} from '../../../../src/audio/score/reactions.js';
import { SCORES } from '../../../../src/data/scores/index.js';

const raider = (state = 'idle') => ({ side: 'enemy', state });
const gameWith = ({ count = 0, fighters = [], lootTime = 0 } = {}) => ({
  combo: { count },
  fighters,
  projectiles: [],
  stage: { spawnQueue: [], zoneIndex: 0, waveIndex: 0 },
  lootTime,
});

const clipsOf = (game, watch) => clipsFor(eventsOf(game, watch));

function comboTo(count) {
  const watch = createWatch();

  return Array.from({ length: count }, (_, i) => clipsOf(gameWith({ count: i + 1 }), watch));
}

describe('the clips that answer a fight', () => {
  it('climb the ladder a step with every hit of a combo, then rock at the top', () => {
    const steps = comboTo(40).map(([{ clip }]) => clip);

    expect(steps.slice(0, 10)).toEqual(Array.from({ length: 10 }, (_, i) => `hit${i}`));
    expect(new Set(steps.slice(10))).toEqual(new Set(['hit7', 'hit8', 'hit9']));
  });

  it('mark each rank of a combo', () => {
    const marked = comboTo(36)
      .map((clips, i) => [i + 1, clips.length])
      .filter(([, clips]) => clips > 1);

    expect(marked.map(([count]) => count)).toEqual([5, 10, 20, 35]);
  });

  it('say nothing while nothing happens, or as a combo ends', () => {
    const watch = createWatch();
    clipsOf(gameWith({ count: 4 }), watch);

    expect(clipsOf(gameWith({ count: 4 }), watch)).toEqual([]);
    expect(clipsOf(gameWith(), watch)).toEqual([]);
  });

  it('strike a low gong for a raider down, and run up the gongs after the last', () => {
    const watch = createWatch();
    clipsOf(gameWith({ fighters: [raider(), raider()] }), watch);
    const one = clipsOf(gameWith({ fighters: [raider('ko'), raider()] }), watch);
    const last = clipsOf(gameWith({ fighters: [raider('ko'), raider('ko')] }), watch);

    expect(one.map(({ clip }) => clip)).toEqual(['down']);
    expect(last.map(({ clip }) => clip)).toEqual(['down', 'cleared']);
  });

  it('are all in the one file of answers, none over full', () => {
    const { clips } = SCORES.phnomDa.fields.answers;

    for (const { clip, level } of comboTo(40).flat()) {
      expect(clips).toHaveProperty(clip);
      expect(level).toBeLessThanOrEqual(1);
    }

    expect(Object.keys(clips)).toEqual(expect.arrayContaining(['down', 'cleared', 'heart']));
  });

  it('leave the end of a boss to his own music', () => {
    const watch = createWatch();
    clipsOf(gameWith({ fighters: [raider()] }), watch);

    expect(clipsOf(gameWith({ lootTime: 1 }), watch)).toEqual([]);
  });

  it('know a heavy blow by how long it stops a hero', () => {
    expect(isStruck({ player: { hitstop: 9 } })).toBe(true);
    expect(isStruck({ player: { hitstop: 4 } })).toBe(false);
  });
});
