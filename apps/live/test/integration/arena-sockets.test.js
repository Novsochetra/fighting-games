import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GAME, makeRoom, startArena, startFlying } from '../support/arena-client.js';

let arena;

beforeEach(async () => {
  arena = await startArena();
});

afterEach(() => arena.stop());

describe('a private arena room over sockets', () => {
  it('seats its maker and a friend in a lobby, with their names, looks and settings', async () => {
    const { welcome, joined, maker, friend } = await makeRoom(arena);
    friend.send({ type: 'ready', ready: true });
    const told = await maker.next('room');

    expect(welcome).toMatchObject({ you: 1, now: arena.clock.time });
    expect(welcome.code).toMatch(/^[A-Z2-9]{6}$/);
    expect(joined.you).toBe(2);
    expect(joined.room).toMatchObject({ phase: 'lobby', open: false, maker: 1, nextAt: null });
    expect(told.room.pilots).toEqual([
      { id: 1, name: 'Dara', look: 0, ready: false },
      { id: 2, name: 'Vanna', look: 3, ready: true },
    ]);
    expect(told.room.settings).toEqual({
      map: 0,
      maps: 3,
      bots: 3,
      level: 1,
      seconds: 300,
      goal: 10,
    });
  });

  it('lets only the maker set and start', async () => {
    const pair = await makeRoom(arena);
    pair.friend.send({ type: 'set', goal: 1 });
    pair.friend.send({ type: 'start' });
    await pair.friend.settled();
    const { room, now } = await startFlying(pair, { seconds: 60 });

    expect(room.settings).toMatchObject({ goal: 10, seconds: 60, bots: 1 });
    expect([room.startsAt, room.endsAt]).toEqual([now + 4000, now + 64_000]);
    expect(Object.keys(room.tally)).toEqual(['1', '2', '11']);
  });

  it('passes states on to the others, never back, and only for pilots the sender flies', async () => {
    const pair = await makeRoom(arena);
    const { maker, friend } = pair;
    await startFlying(pair);
    friend.send({ type: 'state', id: 1, s: [666] });
    friend.send({ type: 'state', id: 11, s: [666] });
    await friend.settled();
    maker.send({ type: 'state', id: 1, s: [1, 2] });
    maker.send({ type: 'state', id: 11, s: [3] });
    await maker.settled();
    const atFriend = await friend.next('skies', ({ s }) => s[11]);
    friend.send({ type: 'state', id: 2, s: [4] });
    const atMaker = await maker.next('skies');

    expect(atFriend.s).toEqual({ 1: [1, 2], 11: [3] });
    expect(atMaker).toEqual({ type: 'skies', now: arena.clock.time, s: { 2: [4] } });
  });

  it('passes an event to the others, or to the owner of the pilot it is for', async () => {
    const { maker, friend, code } = await makeRoom(arena);
    const third = arena.connect('join', { code });
    await third.next('welcome');
    friend.send({ type: 'event', id: 2, kind: 'fire', n: [5] });
    const shot = await Promise.all([maker.next('event'), third.next('event')]);
    friend.send({ type: 'event', id: 2, kind: 'hit', n: [], to: 11 });
    friend.send({ type: 'event', id: 1, kind: 'spoof', n: [] });
    friend.send({ type: 'event', id: 11, kind: 'spoof', n: [] });
    const hit = await maker.next('event');
    await friend.settled();
    await third.settled();

    expect(shot[0]).toEqual({ type: 'event', id: 2, kind: 'fire', n: [5] });
    expect(shot[1]).toEqual(shot[0]);
    expect(hit).toEqual({ type: 'event', id: 2, kind: 'hit', n: [] });
    expect([...friend.unread, ...third.unread].filter(({ type }) => type === 'event')).toEqual([]);
  });

  it('counts only an owner’s own downs, and ends the match at the goal', async () => {
    const pair = await makeRoom(arena);
    const { maker, friend } = pair;
    await startFlying(pair, { goal: 2 });
    maker.send({ type: 'down', id: 2, by: 1 });
    await maker.settled();
    friend.send({ type: 'down', id: 2, by: 1 });
    friend.send({ type: 'down', id: 2, by: 1 });
    const first = await maker.next('down');
    await friend.settled();
    maker.send({ type: 'down', id: 11, by: 1 });
    const over = await friend.next('over');
    const { room } = await friend.next('room', (message) => message.room.phase === 'over');

    expect(first).toEqual({
      type: 'down',
      id: 2,
      by: 1,
      tally: { 1: [1, 0], 2: [0, 1], 11: [0, 0] },
    });
    expect(over).toEqual({ type: 'over', winner: 1, tally: { 1: [2, 0], 2: [0, 1], 11: [0, 1] } });
    expect(room.nextAt).toBeNull();

    maker.send({ type: 'again' });
    const lobby = await friend.next('room', (message) => message.room.phase === 'lobby');
    expect(lobby.room).toMatchObject({ startsAt: null, endsAt: null });
  });

  it('ends the match when its time is up', async () => {
    const pair = await makeRoom(arena);
    await startFlying(pair, { seconds: 60 });
    arena.clock.time += 64_000;
    const over = await pair.friend.next('over');

    expect(over).toEqual({ type: 'over', winner: 0, tally: { 1: [0, 0], 2: [0, 0], 11: [0, 0] } });
  });

  it('lets a late pilot fly at once, and hands the room on when the maker goes', async () => {
    const pair = await makeRoom(arena);
    await startFlying(pair);
    const late = arena.connect('join', { code: pair.code });
    const welcome = await late.next('welcome');
    pair.maker.socket.close();
    const { room } = await late.next('room', (message) => message.room.pilots.length === 2);

    expect(welcome.room.phase).toBe('flying');
    expect(welcome.room.tally[3]).toEqual([0, 0]);
    expect(room.maker).toBe(2);
    expect(Object.keys(room.tally)).toEqual(['2', '3', '11']);
  });

  it('counts who is flying, and forgets the room when the last one goes', async () => {
    const status = async () => (await fetch(`${arena.url}/api/arena/status?game=${GAME}`)).json();
    const { maker, friend } = await makeRoom(arena);
    const busy = await status();
    maker.socket.close();
    await friend.next('room');
    friend.socket.close();
    await friend.closed;
    await expect.poll(status).toEqual({ pilots: 0, rooms: 0 });

    expect(busy).toEqual({ pilots: 2, rooms: 1 });
  });
});

describe('a public arena room over sockets', () => {
  it('starts at once with bots, and gives the next to join a bot’s place', async () => {
    const first = arena.connect('quick');
    const welcome = await first.next('welcome');
    const second = arena.connect('quick', { name: 'Vanna' });
    const joined = await second.next('welcome');

    expect(welcome.room).toMatchObject({ phase: 'flying', open: true, maker: 1 });
    expect(welcome.room.startsAt).toBe(arena.clock.time + 4000);
    expect(welcome.room.settings.bots).toBe(3);
    expect(Object.keys(welcome.room.tally)).toEqual(['1', '11', '12', '13']);
    expect(joined.code).toBe(welcome.code);
    expect(joined.room.settings.bots).toBe(2);
    expect(Object.keys(joined.room.tally)).toEqual(['1', '2', '11', '12']);
  });

  it('flies the next map 12 s after a match is over', async () => {
    const pilot = arena.connect('quick');
    const { room } = await pilot.next('welcome');
    arena.clock.time = room.endsAt;
    await pilot.next('over');
    const over = await pilot.next('room');
    pilot.send({ type: 'again' });
    await pilot.settled();
    arena.clock.time = over.room.nextAt;
    const next = await pilot.next('room');

    expect(over.room).toMatchObject({ phase: 'over', nextAt: room.endsAt + 12_000 });
    expect(next.room).toMatchObject({ phase: 'flying', settings: { map: 1 }, nextAt: null });
  });
});
