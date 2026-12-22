import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GAME, makeRoom, SITE, startArena, startFlying } from '../support/arena-client.js';

let arena;

beforeEach(async () => {
  arena = await startArena();
});

afterEach(() => arena.stop());

describe('the arena’s refusals', () => {
  it('refuse another site, an unlisted game and an unknown role before the upgrade', async () => {
    const stranger = arena.connect('make', { origin: 'https://evil.example' });
    const otherGame = arena.connect('make', { game: 'kit-luy' });
    const badRole = arena.connect('watch');

    expect(await stranger.refused).toBe(403);
    expect(await otherGame.refused).toBe(400);
    expect(await badRole.refused).toBe(400);
  });

  it('close with a word a bad name, a bad code, no such room and a full room', async () => {
    const { code } = await makeRoom(arena);
    const full = Array.from({ length: 6 }, () => arena.connect('join', { code }));
    await Promise.all(full.map((pilot) => pilot.next('welcome')));

    expect(await arena.connect('make', { name: 'admin' }).closed).toEqual({
      code: 4400,
      reason: 'bad-name',
    });
    expect(await arena.connect('join', { code: '!!' }).closed).toEqual({
      code: 4404,
      reason: 'no-room',
    });
    expect(await arena.connect('join', { code: 'ABCDEF' }).closed).toEqual({
      code: 4404,
      reason: 'no-room',
    });
    expect(await arena.connect('join', { code }).closed).toEqual({ code: 4409, reason: 'full' });
  });

  it('let one address hold four sockets, and a new one once one closes', async () => {
    const address = '10.9.9.9';
    const held = Array.from({ length: 4 }, () => arena.connect('make', { address }));
    await Promise.all(held.map((pilot) => pilot.next('welcome')));
    const fifth = arena.connect('make', { address });

    expect(await fifth.closed).toEqual({ code: 4429, reason: 'slow-down' });
    held[0].socket.close();
    await held[0].closed;
    arena.clock.time += 60_000;
    expect((await arena.connect('make', { address }).next('welcome')).you).toBe(1);
  });

  it('let one address make six rooms a minute', async () => {
    const address = '10.8.8.8';
    for (let i = 0; i < 6; i++) {
      const pilot = arena.connect('make', { address });
      await pilot.next('welcome');
      pilot.socket.close();
      await pilot.closed;
    }

    expect(await arena.connect('quick', { address }).refused).toBe(429);
  });

  it('close a socket that floods, and one that sends too much at once', async () => {
    const flood = arena.connect('make');
    const big = arena.connect('make');
    await Promise.all([flood.next('welcome'), big.next('welcome')]);
    for (let i = 0; i <= 180; i++) {
      flood.send({ type: 'nonsense' });
    }

    big.send({ type: 'look', look: 1, more: 'x'.repeat(1100) });

    expect(await flood.closed).toEqual({ code: 4429, reason: 'slow-down' });
    expect((await big.closed).code).toBe(1009);
  });

  it('give the maker an allowance for each pilot it flies', async () => {
    const pair = await makeRoom(arena);
    await startFlying(pair, { bots: 2 });
    for (const id of [1, 11, 12]) {
      for (let i = 0; i < 150; i++) {
        pair.maker.send({ type: 'state', id, s: [i] });
      }
    }

    await pair.maker.settled();

    expect(pair.maker.socket.readyState).toBe(pair.maker.socket.OPEN);
  });

  it('close a lobby where nothing was sent for 20 minutes', async () => {
    const { maker, friend } = await makeRoom(arena);
    arena.clock.time += 20 * 60_000;

    expect(await maker.closed).toEqual({ code: 4000, reason: 'closed' });
    expect(await friend.closed).toEqual({ code: 4000, reason: 'closed' });
  });

  it('answer the status only to a listed game and the sites it knows', async () => {
    const ask = (game, origin) =>
      fetch(`${arena.url}/api/arena/status?game=${game}`, { headers: { Origin: origin } });
    const known = await ask(GAME, SITE);
    const unlisted = await ask('kit-luy', SITE);
    const stranger = await ask(GAME, 'https://evil.example');
    const posted = await fetch(`${arena.url}/api/arena/status?game=${GAME}`, { method: 'POST' });

    expect(known.headers.get('access-control-allow-origin')).toBe(SITE);
    expect(await known.json()).toEqual({ pilots: 0, rooms: 0 });
    expect([unlisted.status, await unlisted.json()]).toEqual([400, { error: 'bad-game' }]);
    expect(stranger.status).toBe(403);
    expect(posted.status).toBe(404);
  });
});
