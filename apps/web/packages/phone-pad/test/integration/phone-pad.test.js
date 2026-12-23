import { createLiveServer } from '@arcade/live/src/create-live-server.js';
import { afterEach, describe, expect, it } from 'vitest';
import WebSocket from 'ws';
import { BUTTON_INDEX } from '../../src/buttons.js';
import { startPadHost } from '../../src/pad-host.js';
import { startPhonePad } from '../../src/pad-phone.js';
import { withPhonePads } from '../../src/virtual-pads.js';
import { fakeRtc } from '../support/fake-rtc.js';

const SITE = 'https://www.khmerarcade.games';
const GAME = 'steel-and-dust';
const config = {
  origins: [SITE],
  games: [GAME],
  trustProxy: false,
  voice: { url: 'wss://voice.example.test', apiKey: 'k', apiSecret: 's', roomPrefix: '' },
};
const closers = [];

// a browser names the page that opens a socket; ws is told it
class PageSocket extends WebSocket {
  constructor(url) {
    super(url, { origin: SITE });
    this.on('error', () => {});
  }
}

async function startLive() {
  const server = createLiveServer({ config, roomService: {}, logError: () => {} });
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  closers.push(() => server.close());

  return `http://127.0.0.1:${server.address().port}`;
}

async function until(check) {
  for (let i = 0; i < 200; i++) {
    if (check()) {
      return;
    }

    await new Promise((resolve) => setTimeout(resolve, 5));
  }

  throw new Error('waited too long');
}

async function playTogether({ RTCPeerConnection, pingMs } = {}) {
  const liveUrl = await startLive();
  const seen = { host: null, phone: null, asked: [], seat: 0 };
  const host = startPadHost({
    liveUrl,
    game: GAME,
    padPath: '/games/steel-and-dust/pad/',
    WebSocket: PageSocket,
    RTCPeerConnection,
    pingMs,
    onChange: (state) => (seen.host = state),
    onSeat: (slot, seat) => seen.asked.push([slot, seat]),
    seatOf: () => seen.seat,
  });
  await until(() => seen.host?.room);

  const phone = startPhonePad({
    liveUrl,
    game: GAME,
    code: seen.host.room.code,
    WebSocket: PageSocket,
    RTCPeerConnection,
    onChange: (state) => (seen.phone = { ...state }),
  });
  closers.push(
    () => phone.close(),
    () => host.close(),
  );
  await until(() => seen.phone?.status === 'playing' && seen.host.phones.length === 1);

  return { host, phone, seen, navigator: withPhonePads({ getGamepads: () => [null] }, host.pads) };
}

const isDown = (navigator, name) => {
  const pad = navigator.getGamepads().find((each) => each?.id === 'Phone pad 1');

  return pad.buttons[BUTTON_INDEX[name]].pressed;
};

afterEach(() => closers.splice(0).forEach((close) => close()));

describe('a phone as a game’s pad', () => {
  it('plays through the relay when no direct link can open', async () => {
    const { phone, seen, navigator } = await playTogether();

    phone.set('a', true);
    await until(() => isDown(navigator, 'a'));
    phone.set('a', false);
    await until(() => !isDown(navigator, 'a'));

    expect(seen.phone.slot).toBe(1);
    expect(seen.host.phones).toEqual([{ slot: 1, way: 'relay', lag: null }]);
  });

  it('moves to a direct link on one network, and the presses go on it', async () => {
    const { phone, seen, navigator } = await playTogether({ RTCPeerConnection: fakeRtc() });
    await until(() => seen.phone.way === 'direct' && seen.host.phones[0].way === 'direct');

    phone.set('start', true);
    await until(() => isDown(navigator, 'start'));

    expect(seen.host.phones[0]).toMatchObject({ slot: 1, way: 'direct' });
  });

  it('times the direct link by a ping the phone sends straight back', async () => {
    const { seen } = await playTogether({ RTCPeerConnection: fakeRtc(), pingMs: 10 });
    await until(() => seen.host.phones[0]?.lag);

    const { usual, worst } = seen.host.phones[0].lag;

    expect(usual).toBeGreaterThanOrEqual(0);
    expect(worst).toBeGreaterThanOrEqual(usual);
  });

  it('stays on the relay when the phone and the game are on two networks', async () => {
    const { phone, seen, navigator } = await playTogether({
      RTCPeerConnection: fakeRtc({ apart: true }),
    });

    phone.set('b', true);
    await until(() => isDown(navigator, 'b'));

    expect(seen.phone.way).toBe('relay');
  });

  it('asks to be a player, and is the player the game says', async () => {
    const { host, phone, seen } = await playTogether();
    await until(() => seen.phone.seat === 0);

    phone.askSeat(2);
    await until(() => seen.asked.length);

    expect(seen.asked).toEqual([[1, 2]]);
    expect(seen.phone.seat).toBe(2);

    host.tellSeats();
    await until(() => seen.phone.seat === 0);
  });

  it('tells the phone when the game closes its room', async () => {
    const { host, seen } = await playTogether();

    host.close();
    await until(() => seen.phone.status === 'closed');

    expect(seen.phone.reason).toBe('closed');
  });
});
