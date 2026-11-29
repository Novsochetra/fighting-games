import { describe, expect, it } from 'vitest';
import { padCodeOf } from '../../src/pad-phone.js';
import { createPhoneHost, liveUrlFor } from '../../src/phone-host.js';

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

  send() {}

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

describe('the live service a page talks to', () => {
  it('is the one on Railway for the arcade on https', () => {
    expect(liveUrlFor(new URL('https://www.khmerarcade.games/games/x/'), PRODUCTION)).toBe(
      PRODUCTION,
    );
  });

  it('is the Mac’s own for the dev server, by the address the page was opened at', () => {
    expect(liveUrlFor(new URL('http://192.168.1.20:8765/games/x/'), PRODUCTION)).toBe(
      'http://192.168.1.20:8766',
    );
  });
});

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

  it('open a new room once the last one closed', () => {
    const phones = hostOn('https://www.khmerarcade.games/games/steel-and-dust/');
    phones.open(() => {});
    FakeSocket.made[0].end('closed');

    const state = phones.open(() => {});

    expect(state.status).toBe('closed');
    expect(FakeSocket.made).toHaveLength(2);
  });
});
