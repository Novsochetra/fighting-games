import { describe, expect, it } from 'vitest';
import { admit } from '../../../src/arena/arena-admit.js';
import { createArenaRooms, MAX_ROOMS } from '../../../src/arena/arena-rooms.js';

const GAME = 'garuda-skies';

const ask = (role, more) => ({ game: GAME, role, name: 'Dara', look: 0, code: null, ...more });
const enter = (rooms, role, more) => admit(rooms, { ask: ask(role, more), socket: {}, now: 0 });

describe('arena rooms', () => {
  it('seat people in the lowest free seat and pass the maker to the longest seated', () => {
    const rooms = createArenaRooms();
    const { room, seat: first } = enter(rooms, 'make');
    const second = enter(rooms, 'join', { code: room.code }).seat;
    enter(rooms, 'join', { code: room.code });
    rooms.leave(room, first);
    const late = enter(rooms, 'join', { code: room.code.toLowerCase() }).seat;

    expect(late.id).toBe(1);
    expect(room.makerId).toBe(second.id);
    rooms.leave(room, second);
    expect(room.makerId).toBe(3);
  });

  it('are gone once the last person leaves, its tally with whoever left', () => {
    const rooms = createArenaRooms();
    const { room, seat } = enter(rooms, 'make');
    const friend = enter(rooms, 'join', { code: room.code }).seat;
    rooms.leave(room, friend);
    const kept = Object.keys(room.tally);
    rooms.leave(room, seat);

    expect(kept).toEqual(['1', '11', '12', '13']);
    expect(rooms.size()).toBe(0);
  });

  it('start a public room at once, and fill it before making another', () => {
    const rooms = createArenaRooms();
    const first = enter(rooms, 'quick');
    for (let i = 1; i < 8; i++) {
      enter(rooms, 'quick');
    }

    const ninth = enter(rooms, 'quick');

    expect(first.room.phase).toBe('flying');
    expect(first.room.seats.size).toBe(8);
    expect(ninth.room.code).not.toBe(first.room.code);
    expect(rooms.countsOf(GAME)).toEqual({ pilots: 9, rooms: 2 });
    expect(rooms.countsOf('kit-luy')).toEqual({ pilots: 0, rooms: 0 });
  });

  it('turn away a full room, a code of no room or another game, and a bad name', () => {
    const rooms = createArenaRooms();
    const { room } = enter(rooms, 'make');
    for (let i = 1; i < 8; i++) {
      enter(rooms, 'join', { code: room.code });
    }

    expect(enter(rooms, 'join', { code: room.code })).toEqual({ reason: 'full' });
    expect(enter(rooms, 'join', { code: 'ABCDEF' })).toEqual({ reason: 'no-room' });
    expect(enter(rooms, 'join', { code: 'nope' })).toEqual({ reason: 'no-room' });
    expect(enter(rooms, 'join', { code: room.code, game: 'kit-luy' })).toEqual({
      reason: 'no-room',
    });
    expect(enter(rooms, 'make', { name: '1' })).toEqual({ reason: 'bad-name' });
    expect(rooms.size()).toBe(1);
  });

  it('hold no more than their limit of rooms', () => {
    const rooms = createArenaRooms();
    for (let i = 0; i < MAX_ROOMS; i++) {
      enter(rooms, 'make');
    }

    expect(enter(rooms, 'make')).toEqual({ reason: 'busy' });
    expect(enter(rooms, 'quick')).toEqual({ reason: 'busy' });
  });
});
