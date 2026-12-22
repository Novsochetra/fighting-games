import { describe, expect, it } from 'vitest';
import {
  backToLobby,
  countDown,
  finishMatch,
  goalReached,
  startMatch,
  startNextMatch,
  winnerOf,
} from '../../../src/arena/arena-match.js';
import { createArenaRooms } from '../../../src/arena/arena-rooms.js';
import { botIds, ownsPilot } from '../../../src/arena/arena-seats.js';

const GAME = 'garuda-skies';

function roomOf(people, { open = false } = {}) {
  const rooms = createArenaRooms();
  const room = rooms.open({ game: GAME, open });
  const seats = Array.from({ length: people }, () => rooms.sit(room, {}, 0));

  return { rooms, room, seats };
}

describe('arena seats', () => {
  it('give a private room the bots it asks for, never past 8 seats', () => {
    const { room } = roomOf(3);
    room.settings.bots = 7;

    expect(botIds(room)).toEqual([11, 12, 13, 14, 15]);
  });

  it('fill a public room to four with bots', () => {
    expect(botIds(roomOf(1, { open: true }).room)).toEqual([11, 12, 13]);
    expect(botIds(roomOf(5, { open: true }).room)).toEqual([]);
  });

  it('let a pilot speak for itself, and the maker for the bots too', () => {
    const { room, seats } = roomOf(2);
    const [maker, friend] = seats;

    expect([1, 2, 11, 14].map((id) => ownsPilot(room, maker, id))).toEqual([
      true,
      false,
      true,
      false,
    ]);
    expect([1, 2, 11].map((id) => ownsPilot(room, friend, id))).toEqual([false, true, false]);
  });
});

describe('an arena match', () => {
  it('starts after a countdown with every seat at nothing', () => {
    const { room } = roomOf(2);
    room.tally[1] = [4, 2];
    startMatch(room, 1000);

    expect([room.phase, room.startsAt, room.endsAt, room.nextAt]).toEqual([
      'flying',
      5000,
      305_000,
      null,
    ]);
    expect(room.tally[1]).toEqual([0, 0]);
    expect(Object.keys(room.tally)).toEqual(['1', '2', '11', '12', '13']);
  });

  it('counts a down once in a second and a half, a point only for another seat', () => {
    const { room } = roomOf(2);
    startMatch(room, 0);

    expect(countDown(room, { id: 2, by: 1 }, 10_000)).toEqual({ id: 2, by: 1 });
    expect(countDown(room, { id: 2, by: 1 }, 11_499)).toBeNull();
    expect(countDown(room, { id: 2, by: 2 }, 11_500)).toEqual({ id: 2, by: 2 });
    expect(countDown(room, { id: 1, by: 17 }, 11_500)).toEqual({ id: 1, by: 0 });
    expect(room.tally[1]).toEqual([1, 1]);
    expect(room.tally[2]).toEqual([0, 2]);
  });

  it('knows when somebody reached the goal', () => {
    const { room } = roomOf(2);
    room.settings.goal = 2;
    room.tally[1] = [1, 0];
    const before = goalReached(room);
    room.tally[11] = [2, 0];

    expect([before, goalReached(room)]).toEqual([false, true]);
  });

  it('names the most points, then the fewest downs, else nobody', () => {
    expect(winnerOf({ 1: [2, 1], 2: [3, 4], 11: [1, 0] })).toBe(2);
    expect(winnerOf({ 1: [3, 2], 2: [3, 1] })).toBe(2);
    expect(winnerOf({ 1: [3, 1], 2: [3, 1] })).toBe(0);
    expect(winnerOf({ 1: [0, 0] })).toBe(0);
    expect(winnerOf({})).toBe(0);
  });

  it('sends a private room back to its lobby with nobody ready', () => {
    const { room, seats } = roomOf(1);
    seats[0].ready = true;
    startMatch(room, 0);
    finishMatch(room, 10);
    const { nextAt } = room;
    backToLobby(room);

    expect(nextAt).toBeNull();
    expect([room.phase, room.startsAt, room.endsAt, seats[0].ready]).toEqual([
      'lobby',
      null,
      null,
      false,
    ]);
  });

  it('gives a public room its next map 12 s after, wrapping at the last', () => {
    const { room } = roomOf(1, { open: true });
    startMatch(room, 0);
    finishMatch(room, 1000);
    const { nextAt } = room;
    room.settings.map = 2;
    startNextMatch(room, nextAt);

    expect(nextAt).toBe(13_000);
    expect(room.settings.map).toBe(0);
    expect(room.phase).toBe('flying');
  });
});
