import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { Room } from '../../../src/online/room.js';

class FakeSocket {
  static OPEN = 1;

  constructor(address) {
    Object.assign(this, { address, readyState: 1, sent: [], listeners: {} });
  }

  addEventListener(type, listener) {
    this.listeners[type] = listener;
  }

  send(text) {
    this.sent.push(JSON.parse(text));
  }

  close() {
    this.readyState = 3;
  }

  says(message) {
    this.listeners.message({ data: JSON.stringify(message) });
  }
}

function join() {
  const hears = { room: vi.fn(), news: vi.fn(), closed: vi.fn() };
  const window = {
    WebSocket: FakeSocket,
    location: { protocol: 'https:', hostname: 'www.khmerarcade.games' },
    setInterval,
    clearInterval,
  };
  const room = new Room({ window, ask: { role: 'make', name: 'Red Hawk', look: 0 }, hears });

  return { room, hears, socket: room.socket };
}

const welcome = { type: 'welcome', code: 'ABC234', you: 1, now: 5000, room: { maker: 1 } };

beforeEach(() => vi.useFakeTimers());
afterEach(() => vi.useRealTimers());

describe('one place in a room', () => {
  it('learns its code, its seat and the room from the welcome', () => {
    const { room, hears, socket } = join();
    socket.says(welcome);

    expect(room).toMatchObject({ status: 'open', code: 'ABC234', you: 1 });
    expect(room.isMaker()).toBe(true);
    expect(hears.room).toHaveBeenCalledWith(room);
  });

  it('passes on the news of a match and pings while it lives', () => {
    const { room, hears, socket } = join();
    socket.says(welcome);
    socket.says({ type: 'down', id: 2, by: 1 });
    vi.advanceTimersByTime(6000);
    room.leave();
    vi.advanceTimersByTime(60_000);

    expect(hears.news).toHaveBeenCalledWith({ type: 'down', id: 2, by: 1 });
    expect(socket.sent.filter(({ type }) => type === 'ping')).toHaveLength(2);
    expect(hears.closed).not.toHaveBeenCalled();
  });

  it('shrugs off a message that is not JSON, and says nothing on a closed line', () => {
    const { room, socket } = join();
    socket.listeners.message({ data: '{oops' });
    socket.readyState = 0;
    room.say({ type: 'start' });

    expect(socket.sent).toEqual([]);
  });

  it.each([
    [4400, 'That callsign cannot fly'],
    [4404, 'No room has that code'],
    [4409, 'That room is full'],
    [4429, 'Too many tries. Wait a minute'],
    [4503, 'The server is full. Try later'],
    [4000, 'The room was closed'],
    [1006, 'The server does not answer'],
  ])('says why the line closed with %i', (code, words) => {
    const { room, hears, socket } = join();
    socket.listeners.close({ code });

    expect([room.status, room.error]).toEqual(['closed', words]);
    expect(hears.closed).toHaveBeenCalledTimes(1);
  });

  it('calls a line that drops after the welcome lost', () => {
    const { room, socket } = join();
    socket.says(welcome);
    socket.listeners.close({ code: 1006 });

    expect(room.error).toBe('The connection was lost');
  });
});
