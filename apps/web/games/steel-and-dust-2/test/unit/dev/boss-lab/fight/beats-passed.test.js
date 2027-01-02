import { describe, expect, it } from 'vitest';
import { beatsPassed } from '../../../../../dev/boss-lab/src/fight/beats-passed.js';

const BEATS = { up: 10, lands: 50, over: 92, bursts: [20, 50] };
const passedAt = (act, roused = false) =>
  beatsPassed({ duel: { acts: [act], roused } }, () => BEATS);

describe('the beats a move came to on a tick', () => {
  it('are told in plain words', () => {
    expect(passedAt({ last: 10, age: 11 })).toEqual(['fist up']);
    expect(passedAt({ last: 50, age: 51 })).toEqual(['lands', 'shots']);
  });

  it('are told once, on the tick they came', () => {
    expect(passedAt({ last: 11, age: 12 })).toEqual([]);
  });

  it('are not missed when he is angry and goes more than a tick at a time', () => {
    expect(passedAt({ last: 10.6, age: 11.8 }, true)).toEqual(['fist up']);
  });

  it('leave out the ones that have no words', () => {
    expect(passedAt({ last: 92, age: 93 })).toEqual([]);
  });
});
