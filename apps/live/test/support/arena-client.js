import WebSocket from 'ws';
import { createLiveServer } from '../../src/create-live-server.js';

export const SITE = 'https://www.khmerarcade.games';
export const GAME = 'garuda-skies';

const config = {
  origins: [SITE],
  games: [GAME],
  // each client names an address of its own, as visitors behind Railway's proxy have
  trustProxy: true,
  voice: { url: 'wss://voice.example.test', apiKey: 'k', apiSecret: 's', roomPrefix: '' },
};

function listen(socket) {
  const unread = [];
  const waiting = [];

  socket.on('message', (raw) => {
    const message = JSON.parse(String(raw));
    const i = waiting.findIndex((wait) => wait.fits(message));
    if (i < 0) {
      unread.push(message);
    } else {
      waiting.splice(i, 1)[0].resolve(message);
    }
  });

  function next(type, matches = () => true) {
    const fits = (message) => message.type === type && matches(message);
    const i = unread.findIndex(fits);

    return i < 0
      ? new Promise((resolve) => waiting.push({ fits, resolve }))
      : Promise.resolve(unread.splice(i, 1)[0]);
  }

  return { next, unread };
}

export async function startArena() {
  const clock = { time: 1_000_000 };
  const sockets = [];
  const server = createLiveServer({
    config,
    roomService: {},
    now: () => clock.time,
    logError: () => {},
  });
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const host = `127.0.0.1:${server.address().port}`;
  let visitors = 0;

  function connect(role, { game = GAME, name = 'Dara', origin = SITE, address, ...more } = {}) {
    const query = new URLSearchParams({ game, role, name, ...more });
    visitors += 1;
    const headers = { 'x-forwarded-for': address ?? `10.0.0.${visitors}` };
    const socket = new WebSocket(`ws://${host}/api/arena?${query}`, { origin, headers });
    socket.on('error', () => {});
    sockets.push(socket);

    const closed = new Promise((resolve) => {
      socket.on('close', (code, reason) => resolve({ code, reason: String(reason) }));
    });
    const refused = new Promise((resolve) => {
      socket.on('unexpected-response', (_, response) => resolve(response.statusCode));
    });
    const send = (message) => socket.send(JSON.stringify(message));

    // once the pong is back, the service has read all this socket sent before it
    async function settled() {
      send({ type: 'ping', t: 0 });
      await heard.next('pong');
    }

    const heard = listen(socket);

    return { socket, ...heard, send, settled, closed, refused };
  }

  function stop() {
    sockets.forEach((socket) => socket.terminate());
    server.close();
  }

  return { connect, clock, url: `http://${host}`, stop };
}

export async function makeRoom(arena) {
  const maker = arena.connect('make');
  const welcome = await maker.next('welcome');
  const friend = arena.connect('join', { code: welcome.code, name: 'Vanna', look: '3' });
  const joined = await friend.next('welcome');
  await maker.next('room');

  return { maker, friend, welcome, joined, code: welcome.code };
}

export async function startFlying({ maker, friend }, settings = {}) {
  maker.send({ type: 'set', bots: 1, ...settings });
  maker.send({ type: 'start' });
  const flying = ({ room }) => room.phase === 'flying';
  const [started] = await Promise.all([maker.next('room', flying), friend.next('room', flying)]);

  return started;
}
