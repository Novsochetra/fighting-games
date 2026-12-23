import { describe, expect, it, vi } from 'vitest';
import { keyTarget } from '../../../src/input/key-actions.js';
import { createPlayerSeats, padKey, phoneKey } from '../../../src/input/player-seats.js';
import { createSeatWatch } from '../../../src/input/seat-watch.js';
import { startingPad, testPad } from '../../support/test-pads.js';

function openSeats() {
  const seats = createPlayerSeats();
  seats.onChange = vi.fn();

  return { seats, watch: createSeatWatch(seats) };
}

describe('the second seat', () => {
  it('goes to the first pad whose START goes down while the players screen waits', () => {
    const { seats, watch } = openSeats();
    watch([testPad(0), testPad(1)], true);
    watch([testPad(0), startingPad(1)], true);

    expect(seats.partner).toEqual({ kind: 'pad', key: padKey(testPad(1)) });
    expect(seats.onChange).toHaveBeenCalledTimes(1);
  });

  it('takes no pad whose START was already down as the screen opened', () => {
    const { seats, watch } = openSeats();
    watch([startingPad(0)], false);
    watch([startingPad(0)], true);
    watch([startingPad(0)], true);

    expect(seats.partner).toBeNull();
  });

  it('takes no START outside the players screen, nor on the pad that opened it', () => {
    const { seats, watch } = openSeats();
    watch([testPad(0)], false);
    watch([startingPad(0)], false);
    seats.openedBy(padKey(testPad(0)));
    watch([testPad(0)], true);
    watch([startingPad(0)], true);

    expect(seats.partner).toBeNull();
    expect(seats.player).toBe(padKey(testPad(0)));
  });

  it('stays with who has it when another pad presses START', () => {
    const { seats, watch } = openSeats();
    seats.takePartner({ kind: 'keys' });
    watch([testPad(0)], true);
    watch([startingPad(0)], true);

    expect(seats.usesKeys()).toBe(true);
  });

  it('is empty again once its pad is put away', () => {
    const { seats, watch } = openSeats();
    seats.takePartner({ kind: 'pad', key: padKey(testPad(1)) });
    watch([testPad(0), testPad(1)], true);
    expect(seats.partner).not.toBeNull();
    watch([testPad(0), null], true);

    expect(seats.partner).toBeNull();
  });
});

describe('a phone that joins', () => {
  it('is the player whose box shows the code, which then goes away', () => {
    const { seats } = openSeats();
    seats.showCode(1);
    seats.phoneJoined('Phone pad 1');

    expect(seats.seatOfPhone('Phone pad 1')).toBe(1);
    expect(seats.showing).toBe(0);
  });

  it('has no seat while no box shows the code', () => {
    const { seats } = openSeats();
    seats.phoneJoined('Phone pad 1');

    expect(seats.seatOfPhone('Phone pad 1')).toBe(0);
  });
});

describe('a phone that says who it is', () => {
  it('takes the seat it asks for, and leaves the one it had', () => {
    const { seats } = openSeats();
    seats.phoneAsks('Phone pad 1', 2);
    expect(seats.seatOfPhone('Phone pad 1')).toBe(2);
    seats.phoneAsks('Phone pad 1', 1);

    expect(seats.seatOfPhone('Phone pad 1')).toBe(1);
    expect(seats.partner).toBeNull();
  });

  it('takes a seat over from another phone, which then has none', () => {
    const { seats } = openSeats();
    seats.phoneAsks('Phone pad 1', 2);
    seats.phoneAsks('Phone pad 2', 2);

    expect(seats.seatOfPhone('Phone pad 1')).toBe(0);
    expect(seats.seatOfPhone('Phone pad 2')).toBe(2);
  });

  it('takes no seat the game does not have', () => {
    const { seats } = openSeats();
    seats.phoneAsks('Phone pad 1', 3);

    expect(seats.seatOfPhone('Phone pad 1')).toBe(0);
  });

  it('is told once a gamepad that opens the players screen takes its seat', () => {
    const { seats } = openSeats();
    seats.phoneAsks('Phone pad 1', 1);
    seats.onChange.mockClear();
    seats.openedBy(padKey(testPad(0)));

    expect(seats.seatOfPhone('Phone pad 1')).toBe(0);
    expect(seats.onChange).toHaveBeenCalledTimes(1);
  });

  it('stays Player 1 when the keys open the players screen, as a gamepad does not', () => {
    const { seats } = openSeats();
    seats.phoneAsks('Phone pad 1', 1);
    seats.openedBy(null);
    expect(seats.player).toBe(phoneKey('Phone pad 1'));
    seats.openedBy(padKey(testPad(0)));
    seats.openedBy(null);

    expect(seats.player).toBeNull();
  });
});

describe('a keyboard shared by two', () => {
  const game = { input: { own: 'player' }, coop: { input: { own: 'partner' } } };

  it('gives the arrows and the keys round them to Player 2', () => {
    const { seats } = openSeats();
    seats.takePartner({ kind: 'keys' });
    expect(keyTarget('ArrowLeft', { game, seats })).toEqual({
      input: game.coop.input,
      action: 'left',
    });
    expect(keyTarget('Comma', { game, seats })).toEqual({
      input: game.coop.input,
      action: 'light',
    });
    expect(keyTarget('KeyA', { game, seats })).toEqual({ input: game.input, action: 'left' });
    expect(keyTarget('KeyJ', { game, seats })).toEqual({ input: game.input, action: 'light' });
  });

  it('leaves every key to Player 1 when Player 2 has a pad', () => {
    const { seats } = openSeats();
    seats.takePartner({ kind: 'pad', key: '0:Pad' });
    expect(keyTarget('ArrowLeft', { game, seats })).toEqual({ input: game.input, action: 'left' });
    expect(keyTarget('Comma', { game, seats })).toBeNull();
  });
});
