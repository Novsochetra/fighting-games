import { describe, expect, it } from 'vitest';
import { CLIMB, LANE, LIMB, PERCHED } from '../../../../src/data/gallop-fight.js';
import { gallopCalls } from '../../../../src/sim/gallop/calls.js';
import { sendAboard, yetToBoard } from '../../../../src/sim/gallop/climbers.js';
import { laneEnd } from '../../../../src/sim/gallop/lane.js';

describe('the lane Balaha draws in', () => {
  it('ends the road behind him while he draws the raft, and only then', () => {
    expect(laneEnd({ gallop: { horse: { mode: 'pulling', x: 500 } } })).toBe(500 - LANE);
    expect(laneEnd({ gallop: { horse: { mode: 'standing', x: 500 } } })).toBe(Infinity);
    expect(laneEnd({ gallop: null })).toBe(Infinity);
  });
});

describe('a wave on the raft', () => {
  const calls = (raftX, held, standing = 0) =>
    gallopCalls(
      {
        gallop: {
          run: { beat: 0, held },
          beats: [{ to: 100, wave: 0, calm: 30 }],
          lake: { from: 1000 },
        },
        stage: { waveIndex: -1 },
        boats: [{ run: {}, x: raftX }],
      },
      standing,
    );

  it('comes once the raft has lain at its place its while, with the raiders all down', () => {
    expect(calls(1100, 30)).toBe(true);
    expect(calls(1050, 30)).toBe(false);
    expect(calls(1100, 10)).toBe(false);
    expect(calls(1100, 30, 1)).toBe(false);
  });
});

describe('a diver on the raft', () => {
  const game = (waveIndex = 0) => ({
    gallop: { index: 1, climbers: [], perched: [] },
    stage: { zoneIndex: 1, waveIndex },
  });

  it('comes up out of the lake, where anyone else takes a boat', () => {
    const fought = game();

    expect(sendAboard(fought, 'diver')).toBe(true);
    expect(sendAboard(fought, 'poler')).toBe(false);
    expect(fought.gallop.climbers).toEqual([{ kind: 'diver', along: CLIMB.along[0], time: 0 }]);
    expect(yetToBoard(fought)).toBe(1);
  });

  it('waits in the drowned tree instead in the last wave, and a poler with him', () => {
    const fought = game(LIMB.wave);

    expect(sendAboard(fought, 'diver')).toBe(true);
    expect(sendAboard(fought, 'poler')).toBe(true);
    expect(sendAboard(fought, 'prow')).toBe(false);
    expect(fought.gallop.climbers).toEqual([]);
    expect(fought.gallop.perched.map(({ kind }) => kind)).toEqual(PERCHED.kinds);
    expect(yetToBoard(fought)).toBe(2);
    expect(sendAboard(game(1), 'poler')).toBe(false);
  });
});
