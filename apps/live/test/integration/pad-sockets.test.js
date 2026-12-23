import { afterEach, describe, expect, it } from 'vitest';
import WebSocket from 'ws';
import { createLiveServer } from '../../src/create-live-server.js';

const SITE = 'https://www.khmerarcade.games';
const GAME = 'steel-and-dust';
const PAD = '/games/steel-and-dust/pad/';
const config = {
  origins: [SITE],
  games: [GAME],
  trustProxy: false,
  voice: { url: 'wss://voice.example.test', apiKey: 'k', apiSecret: 's', roomPrefix: '' },
};
let running;
const LAN = '192.168.1.20';
const sockets = [];

async function startLive(overrides = {}) {
  const server = createLiveServer({
    config: { ...config, ...overrides },
    roomService: {},
    logError: () => {},
  });
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  running = server;

  return `ws://127.0.0.1:${server.address().port}/api/pad`;
}

function connect(url, origin = SITE) {
  const socket = new WebSocket(url, { origin });
  const heard = [];
  const waiting = [];
  // a refused socket reports its refusal as an error too; the test reads it from the response
  socket.on('error', () => {});
  socket.on('message', (raw) => {
    const message = JSON.parse(String(raw));
    heard.push(message);
    waiting.filter((wait) => wait.type === message.type).forEach((wait) => wait.resolve(message));
  });
  sockets.push(socket);

  const next = (type) => new Promise((resolve) => waiting.push({ type, resolve }));
  const closed = new Promise((resolve) => {
    socket.on('close', (code, reason) => resolve({ code, reason: String(reason) }));
  });
  const refused = new Promise((resolve) => {
    socket.on('unexpected-response', (_, response) => resolve(response.statusCode));
  });

  return { socket, heard, next, closed, refused };
}

async function openRoom(base) {
  const host = connect(`${base}?role=host&game=${GAME}&pad=${PAD}`);
  const room = await host.next('room');

  return { host, room };
}

const joinPhone = (base, code) => connect(`${base}?role=phone&game=${GAME}&code=${code}`);

afterEach(() => {
  sockets.splice(0).forEach((socket) => socket.terminate());
  running?.close();
});

describe('pad sockets on the live service', () => {
  it('give a game a room with a link and a QR code to its pad page', async () => {
    const { room } = await openRoom(await startLive());

    expect(room.code).toMatch(/^[A-Z2-9]{6}$/);
    expect(room.link).toBe(`${SITE}${PAD}?code=${room.code}`);
    expect(room.qr).toMatch(/^data:image\/svg\+xml;base64,/);
  });

  it('pass a phone’s buttons to the game, and its signals both ways', async () => {
    const base = await startLive();
    const { host, room } = await openRoom(base);
    const phone = joinPhone(base, room.code.toLowerCase());
    const joined = await phone.next('joined');
    await host.next('phone');

    const padHeard = host.next('pad');
    phone.socket.send(JSON.stringify({ type: 'pad', held: 3, seq: 1 }));
    const offerHeard = host.next('signal');
    phone.socket.send(JSON.stringify({ type: 'signal', data: { candidate: null } }));
    const answerHeard = phone.next('signal');
    host.socket.send(JSON.stringify({ type: 'signal', slot: 1, data: { candidate: null } }));

    expect(joined.slot).toBe(1);
    expect(await padHeard).toEqual({ type: 'pad', held: 3, seq: 1, slot: 1 });
    expect(await offerHeard).toEqual({ type: 'signal', data: { candidate: null }, slot: 1 });
    expect(await answerHeard).toEqual({ type: 'signal', data: { candidate: null } });
  });

  it('pass on the player a phone asks to be, and the game’s answer', async () => {
    const base = await startLive();
    const { host, room } = await openRoom(base);
    const phone = joinPhone(base, room.code);
    await phone.next('joined');

    const askHeard = host.next('seat');
    phone.socket.send(JSON.stringify({ type: 'seat', seat: 2 }));
    const answerHeard = phone.next('seat');
    host.socket.send(JSON.stringify({ type: 'seat', slot: 1, seat: 2 }));

    expect(await askHeard).toEqual({ type: 'seat', seat: 2, slot: 1 });
    expect(await answerHeard).toEqual({ type: 'seat', seat: 2 });
  });

  it('tell the game when a phone goes, and close the phones when the game goes', async () => {
    const base = await startLive();
    const { host, room } = await openRoom(base);
    const first = joinPhone(base, room.code);
    const second = joinPhone(base, room.code);
    await Promise.all([first.next('joined'), second.next('joined')]);

    const left = new Promise((resolve) => {
      host.socket.on('message', (raw) => {
        const message = JSON.parse(String(raw));
        if (message.type === 'phone' && !message.on) {
          resolve(message);
        }
      });
    });
    first.socket.close();
    const gone = await left;
    host.socket.close();

    expect(gone.on).toBe(false);
    expect(await second.closed).toEqual({ code: 4000, reason: 'closed' });
  });

  it('send a phone to the Mac’s Wi-Fi address when the game is open on localhost', async () => {
    const base = await startLive({
      origins: ['http://localhost:8765', `http://${LAN}:8765`],
      lanAddress: LAN,
    });
    const host = connect(`${base}?role=host&game=${GAME}&pad=${PAD}`, 'http://localhost:8765');
    const room = await host.next('room');
    const phone = connect(
      `${base}?role=phone&game=${GAME}&code=${room.code}`,
      `http://${LAN}:8765`,
    );

    expect(room.link).toBe(`http://${LAN}:8765${PAD}?code=${room.code}`);
    expect((await phone.next('joined')).slot).toBe(1);
  });

  it('close a phone with a code no room has', async () => {
    const base = await startLive();
    const phone = joinPhone(base, 'ABCDEF');

    expect(await phone.closed).toEqual({ code: 4404, reason: 'no-room' });
  });

  it('refuse a page from another site, a game off the list and a bad pad page', async () => {
    const base = await startLive();
    const stranger = connect(`${base}?role=host&game=${GAME}&pad=${PAD}`, 'https://evil.example');
    const otherGame = connect(`${base}?role=host&game=kit-luy&pad=${PAD}`);
    const badPad = connect(`${base}?role=host&game=${GAME}&pad=//evil.example/`);

    expect(await stranger.refused).toBe(403);
    expect(await otherGame.refused).toBe(400);
    expect(await badPad.refused).toBe(400);
  });
});
