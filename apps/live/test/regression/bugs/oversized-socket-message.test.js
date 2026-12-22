import { afterEach, describe, expect, it } from 'vitest';
import WebSocket from 'ws';
import { createLiveServer } from '../../../src/create-live-server.js';

const SITE = 'https://www.khmerarcade.games';
const GAME = 'steel-and-dust';
const config = {
  origins: [SITE],
  games: [GAME],
  trustProxy: false,
  voice: { url: 'wss://voice.example.test', apiKey: 'k', apiSecret: 's', roomPrefix: '' },
};
let server;

afterEach(() => server?.close());

describe('a socket message over the size limit', () => {
  it('closes its socket and leaves the service running', async () => {
    server = createLiveServer({ config, roomService: {}, logError: () => {} });
    await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
    const host = `127.0.0.1:${server.address().port}`;
    const url = `ws://${host}/api/pad?role=host&game=${GAME}&pad=/games/steel-and-dust/pad/`;
    const socket = new WebSocket(url, { origin: SITE });
    const closed = new Promise((resolve) => socket.on('close', resolve));
    await new Promise((resolve) => socket.on('message', resolve));

    socket.send('x'.repeat(20_000));

    expect(await closed).toBe(1009);
    expect((await fetch(`http://${host}/api/health`)).status).toBe(200);
  });
});
