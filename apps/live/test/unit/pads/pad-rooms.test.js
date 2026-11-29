import { describe, expect, it } from 'vitest';
import { createPadRooms, MAX_PHONES } from '../../../src/pads/pad-rooms.js';

const GAME = 'steel-and-dust';

describe('pad rooms', () => {
  it('open with a code that phones join in the first free slot', () => {
    const rooms = createPadRooms();
    const room = rooms.open({ game: GAME, host: 'host' });

    const first = rooms.join({ game: GAME, code: room.code, phone: 'one' });
    const second = rooms.join({ game: GAME, code: room.code, phone: 'two' });
    rooms.leave(room, first.slot);
    const third = rooms.join({ game: GAME, code: room.code, phone: 'three' });

    expect(room.code).toMatch(/^[A-Z2-9]{6}$/);
    expect([first.slot, second.slot, third.slot]).toEqual([1, 2, 1]);
    expect(room.phones.get(1)).toBe('three');
  });

  it('turn away a phone when the room is full', () => {
    const rooms = createPadRooms();
    const room = rooms.open({ game: GAME, host: 'host' });
    for (let i = 0; i < MAX_PHONES; i++) {
      rooms.join({ game: GAME, code: room.code, phone: `phone-${i}` });
    }

    expect(rooms.join({ game: GAME, code: room.code, phone: 'late' })).toEqual({ reason: 'full' });
  });

  it('know no room by a wrong code, another game or once it closed', () => {
    const rooms = createPadRooms();
    const room = rooms.open({ game: GAME, host: 'host' });
    const otherGame = rooms.join({ game: 'kit-luy', code: room.code, phone: 'one' });
    rooms.close(room);

    expect(otherGame).toEqual({ reason: 'no-room' });
    expect(rooms.join({ game: GAME, code: room.code, phone: 'one' })).toEqual({
      reason: 'no-room',
    });
    expect(rooms.size()).toBe(0);
  });
});
