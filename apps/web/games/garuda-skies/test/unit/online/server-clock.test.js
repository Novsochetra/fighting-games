import { describe, expect, it } from 'vitest';
import { createServerClock } from '../../../src/online/server-clock.js';

const SERVER_AHEAD = 50_000;

function clockAt(local) {
  const time = { local };

  return { time, clock: createServerClock(() => time.local) };
}

// A ping that takes `trip` ms, its answer written `outward` ms after it left.
function ping({ time, clock }, trip, outward = trip / 2) {
  const sentAt = time.local;
  time.local += trip;
  clock.hear({ t: sentAt, now: sentAt + SERVER_AHEAD + outward });
}

describe('the server’s clock as this page guesses it', () => {
  it('takes the welcome’s word until a ping answers', () => {
    const rig = clockAt(1000);
    rig.clock.setRough(1000 + SERVER_AHEAD);

    expect(rig.clock.now()).toBe(1000 + SERVER_AHEAD);
  });

  it('trusts the quickest answer over a slow, lopsided one', () => {
    const rig = clockAt(1000);
    ping(rig, 40);
    ping(rig, 600, 580);

    expect(rig.clock.now()).toBe(rig.time.local + SERVER_AHEAD);
  });

  it('forgets an answer after eight newer ones, so a drifting clock is followed', () => {
    const rig = clockAt(0);
    ping(rig, 10, 9);
    for (let i = 0; i < 8; i++) {
      ping(rig, 100);
    }

    expect(rig.clock.now()).toBe(rig.time.local + SERVER_AHEAD);
  });

  it('keeps a measured time when a later welcome is read', () => {
    const rig = clockAt(0);
    ping(rig, 20);
    rig.clock.setRough(5);

    expect(rig.clock.now()).toBe(rig.time.local + SERVER_AHEAD);
  });
});
