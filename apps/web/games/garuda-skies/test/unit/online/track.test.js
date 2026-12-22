import { describe, expect, it } from 'vitest';
import { TILE } from '../../../src/config.js';
import { createTrack } from '../../../src/online/track.js';

const state = (over) => ({
  x: 0,
  y: 300,
  z: 0,
  heading: 0,
  pitch: 0,
  bank: 0,
  speed: 200,
  turnRate: 0,
  burner: 0,
  hull: 1,
  rollLeft: 0,
  rollSide: 1,
  alive: true,
  ...over,
});

const BEHIND = 110;

function track(...news) {
  const time = { now: 0 };
  const heard = createTrack(() => time.now);
  news.forEach(([at, over]) => heard.hear(state(over), at));

  return {
    heard,

    seenAt: (at) => {
      time.now = at + BEHIND;

      return heard.now();
    },
  };
}

describe('playing back a jet flown on another page', () => {
  it('has nothing to show before the first news', () => {
    expect(track().seenAt(0)).toBeNull();
  });

  it('blends between two pieces of news, a tenth of a second behind', () => {
    const { seenAt } = track([1000, { z: 0, bank: 0 }], [1100, { z: 20, bank: 1 }]);
    const half = seenAt(1050);

    expect(half.z).toBeCloseTo(10);
    expect(half.bank).toBeCloseTo(0.5);
  });

  it('turns the short way past north, and crosses the land’s seam without flying back', () => {
    const from = { heading: 6.2, x: TILE - 5 };
    const { seenAt } = track([1000, from], [1100, { heading: 0.1, x: 5 }]);
    const half = seenAt(1050);

    expect(Math.cos(half.heading)).toBeGreaterThan(0.99);
    expect(half.x).toBeCloseTo(TILE);
  });

  it('flies on the way it was going when news is late, for a quarter second at most', () => {
    const { seenAt } = track([1000, { z: 0 }]);

    expect(seenAt(1100).z).toBeCloseTo(20);
    expect(seenAt(9000).z).toBeCloseTo(52);
  });

  it('holds the first news until its time comes', () => {
    expect(track([1000, { z: 7 }]).seenAt(900).z).toBe(7);
  });

  it('drops news older than what it has', () => {
    const { seenAt } = track([1100, { z: 40 }], [1000, { z: 999 }]);

    expect(seenAt(1100).z).toBeCloseTo(40);
  });

  it('keeps a roll running smoothly, and does not wind a finished one back', () => {
    const { seenAt } = track(
      [1000, { rollLeft: 0.6 }],
      [1100, { rollLeft: 0.4 }],
      [1200, { rollLeft: 1 }],
    );

    expect(seenAt(1050).rollLeft).toBeCloseTo(0.5);
    expect(seenAt(1150).rollLeft).toBe(1);
  });
});
