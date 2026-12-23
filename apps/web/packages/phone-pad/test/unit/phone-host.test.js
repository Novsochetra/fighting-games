import { describe, expect, it } from 'vitest';
import { padCodeOf } from '../../src/pad-phone.js';
import { createPhoneHost } from '../../src/phone-host.js';

const PRODUCTION = 'https://arcadelive-production.up.railway.app';

// a socket that opens nothing: a test makes it say a message or close
class FakeSocket extends EventTarget {
  static OPEN = 1;
  static made = [];

  constructor(url) {
    super();
    this.url = url;
    this.readyState = FakeSocket.OPEN;
    FakeSocket.made.push(this);
  }

  sent = [];

  send(text) {
    this.sent.push(JSON.parse(text));
  }

  close() {}

  say(message) {
    this.dispatchEvent(Object.assign(new Event('message'), { data: JSON.stringify(message) }));
  }

  end(reason) {
    this.dispatchEvent(Object.assign(new Event('close'), { reason }));
  }
}

function hostOn(href) {
  FakeSocket.made = [];
  const window = {
    location: new URL(href),
    navigator: { getGamepads: () => [] },
    WebSocket: FakeSocket,
  };

  return createPhoneHost({
    window,
    game: 'steel-and-dust',
    padPage: 'pad/',
    productionUrl: PRODUCTION,
  });
}

describe('the code a pad page joins with', () => {
  it('is in its address, or none', () => {
    expect(padCodeOf(new URL('https://a.test/pad/?code=ABCDEF'))).toBe('ABCDEF');
    expect(padCodeOf(new URL('https://a.test/pad/'))).toBe('');
  });
});

describe('a game’s phones', () => {
  it('open one room for the game’s pad page, only when asked', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');

    expect(FakeSocket.made).toHaveLength(0);

    phones.open(() => {});
    phones.open(() => {});
    const url = new URL(FakeSocket.made[0].url);

    expect(FakeSocket.made).toHaveLength(1);
    expect(url.origin).toBe('wss://arcadelive-production.up.railway.app');
    expect(url.searchParams.get('pad')).toBe('/games/steel-and-dust/pad/');
  });

  it('tell every listener how the room stands, until it stops listening', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');
    const heard = { panel: [], other: [] };
    const panel = (state) => heard.panel.push(state.status);
    phones.open(panel);
    phones.open((state) => heard.other.push(state.status));

    FakeSocket.made[0].say({ type: 'room', code: 'ABCDEF', link: 'l', qr: 'q' });
    phones.stopListening(panel);
    FakeSocket.made[0].say({ type: 'phone', slot: 1, on: true });

    expect(heard.panel).toEqual(['open']);
    expect(heard.other).toEqual(['open', 'open']);
    expect(phones.phoneCount()).toBe(1);
  });

  it('ask to be a player by their pad’s id, and are told which one they are', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');
    const asked = [];
    phones.onSeat = (id, seat) => {
      asked.push([id, seat]);
      phones.tellSeats();
    };
    phones.seatOf = (id) => (id === asked[0]?.[0] ? asked[0][1] : 0);
    phones.open(() => {});
    const [socket] = FakeSocket.made;
    socket.say({ type: 'phone', slot: 1, on: true });
    socket.say({ type: 'phone', slot: 3, on: true });
    socket.say({ type: 'seat', slot: 3, seat: 2 });

    expect(asked).toEqual([['Phone pad 3', 2]]);
    expect(socket.sent).toEqual([
      { type: 'seat', slot: 1, seat: 0 },
      { type: 'seat', slot: 3, seat: 0 },
      { type: 'seat', slot: 1, seat: 0 },
      { type: 'seat', slot: 3, seat: 2 },
    ]);
  });

  it('can be seated as they join, and are told so at once', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');
    const seated = new Map();
    phones.onJoin = (id) => seated.set(id, 2);
    phones.seatOf = (id) => seated.get(id) ?? 0;
    phones.open(() => {});
    const [socket] = FakeSocket.made;
    socket.say({ type: 'phone', slot: 1, on: true });

    expect(socket.sent).toEqual([{ type: 'seat', slot: 1, seat: 2 }]);
  });

  it('open a new room once the last one closed', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');
    phones.open(() => {});
    FakeSocket.made[0].end('closed');

    const state = phones.open(() => {});

    expect(state.status).toBe('closed');
    expect(FakeSocket.made).toHaveLength(2);
  });
});
