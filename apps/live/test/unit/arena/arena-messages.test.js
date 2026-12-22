import { describe, expect, it } from 'vitest';
import { readArenaMessage } from '../../../src/arena/arena-messages.js';

const read = (message) => readArenaMessage(JSON.stringify(message));
const numbers = (count) => Array.from({ length: count }, (_, i) => i + 0.5);

describe('arena messages', () => {
  it('rebuild each message from the fields its type has', () => {
    expect(read({ type: 'look', look: 15, id: 3 })).toEqual({ type: 'look', look: 15 });
    expect(read({ type: 'ready', ready: false, to: 1 })).toEqual({ type: 'ready', ready: false });
    expect(read({ type: 'start', map: 2 })).toEqual({ type: 'start' });
    expect(read({ type: 'again', x: 1 })).toEqual({ type: 'again' });
    expect(read({ type: 'state', id: 11, s: numbers(16), name: 'x' })).toEqual({
      type: 'state',
      id: 11,
      s: numbers(16),
    });
    expect(read({ type: 'down', id: 2, by: 0, tally: {} })).toEqual({ type: 'down', id: 2, by: 0 });
    expect(read({ type: 'ping', t: 12.5, now: 1 })).toEqual({ type: 'ping', t: 12.5 });
  });

  it('take only the settings a set names, each within its bounds', () => {
    expect(read({ type: 'set', map: 15, seconds: 60, extra: 1 })).toEqual({
      type: 'set',
      settings: { map: 15, seconds: 60 },
    });
    expect(read({ type: 'set' })).toEqual({ type: 'set', settings: {} });

    const bad = { map: 16, maps: 0, bots: 8, level: 3, seconds: 901, goal: 0 };
    for (const [name, value] of Object.entries(bad)) {
      expect(read({ type: 'set', [name]: value })).toBeNull();
    }

    expect(read({ type: 'set', goal: '5' })).toBeNull();
  });

  it('read an event with or without the pilot it is for', () => {
    const event = { type: 'event', id: 1, kind: 'fire', n: [1, 2] };

    expect(read({ ...event, to: 17 })).toEqual({ ...event, to: 17 });
    expect(read(event)).toEqual({ ...event, to: undefined });
    expect(read({ ...event, kind: 'Fire' })).toBeNull();
    expect(read({ ...event, kind: 'a'.repeat(13) })).toBeNull();
    expect(read({ ...event, n: numbers(13) })).toBeNull();
    expect(read({ ...event, to: 0 })).toBeNull();
    expect(read({ ...event, to: 18 })).toBeNull();
  });

  it('drop what is out of bounds, unknown or not JSON', () => {
    expect(read({ type: 'look', look: 16 })).toBeNull();
    expect(read({ type: 'ready', ready: 1 })).toBeNull();
    expect(read({ type: 'state', id: 18, s: [] })).toBeNull();
    expect(read({ type: 'state', id: 1, s: numbers(17) })).toBeNull();
    expect(read({ type: 'state', id: 1, s: [1, null] })).toBeNull();
    expect(read({ type: 'state', id: 1, s: ['2'] })).toBeNull();
    expect(read({ type: 'down', id: 1, by: 18 })).toBeNull();
    expect(read({ type: 'ping' })).toBeNull();
    expect(read({ type: 'toString' })).toBeNull();
    expect(read(null)).toBeNull();
    expect(readArenaMessage('not json')).toBeNull();
  });
});
