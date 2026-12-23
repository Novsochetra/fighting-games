import { describe, expect, it } from 'vitest';
import { moodOf } from '../../../../src/audio/score/mood.js';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';

const missionIndex = MISSIONS.findIndex(({ theme }) => theme === 'phnomDa');
const { zones } = MISSIONS[missionIndex];
const raider = { side: 'enemy', state: 'idle' };
const hero = { hp: 100, maxHp: 100, state: 'idle' };

function gameIn(scene, more = {}) {
  const zoneIndex = zones.findIndex((zone) => zone.scene === scene);

  return {
    mode: 'play',
    missionIndex,
    camera: { x: zones[zoneIndex].left + 100 - VIEW_WIDTH / 2 },
    stage: { zoneIndex, waveIndex: 0, spawnQueue: [] },
    fighters: [],
    player: hero,
    combo: { count: 0 },
    boss: null,
    ultFreeze: 0,
    lootTime: 0,
    ...more,
  };
}

const yeak = (hp) => ({ kind: 'yeak', state: 'idle', entering: false, hp, maxHp: 100 });
const heatOf = (more) => moodOf(gameIn('fields', more)).heat;

describe('the mood of the music', () => {
  it('is the part of the zone on the screen', () => {
    expect(zones.map(({ scene }) => moodOf(gameIn(scene)).section)).toEqual(
      zones.map(({ scene }) => scene),
    );
  });

  it('heats up with raiders about, more on the last wave and in a long combo', () => {
    const stage = { zoneIndex: 0, waveIndex: zones[0].waves.length - 1, spawnQueue: [] };

    expect(heatOf()).toBe(0);
    expect(heatOf({ fighters: [raider] })).toBe(1);
    expect(heatOf({ fighters: [raider], combo: { count: 10 } })).toBe(2);
    expect(heatOf({ fighters: [raider], stage })).toBe(2);
    expect(heatOf({ fighters: [{ ...raider, state: 'ko' }] })).toBe(0);
  });

  it('never gives an ambush away', () => {
    const covers = [{ hider: {}, claim: { zone: 0, wave: 0 } }];
    const lookout = { ...raider, post: { leaptWith: null } };

    expect(heatOf({ covers, fighters: [lookout] })).toBe(0);
    expect(heatOf({ fighters: [{ ...lookout, post: { leaptWith: 20 } }] })).toBe(1);
  });

  it('is of the ground of a boss as soon as the road to him is open', () => {
    const { stage } = gameIn('court');

    expect(moodOf(gameIn('terraces', { stage })).section).toBe('court');
  });

  it("is the boss's once he is met, hotter past half his strength, and at peace after him", () => {
    expect(moodOf(gameIn('court', { boss: yeak(100) }))).toMatchObject({
      section: 'boss',
      heat: 1,
    });
    expect(moodOf(gameIn('court', { boss: yeak(10) })).heat).toBe(2);
    expect(moodOf(gameIn('court', { boss: yeak(0), lootTime: 5 }))).toMatchObject({
      section: 'peace',
      heat: 0,
    });
  });

  it('closes in on a pause, an ultimate and a hero near his end', () => {
    const toneOf = (more) => moodOf(gameIn('fields', more)).tone;

    expect(toneOf()).toBe('clear');
    expect(toneOf({ mode: 'pause' })).toBe('away');
    expect(toneOf({ ultFreeze: 3 })).toBe('ultimate');
    expect(toneOf({ player: { ...hero, hp: 20 } })).toBe('danger');
    expect(toneOf({ player: { ...hero, hp: 0 } })).toBe('clear');
  });
});
