import { describe, expect, it, vi } from 'vitest';
import { keyTarget } from '../../../src/input/key-actions.js';
import { createPartnerSeat, padKey } from '../../../src/input/partner-seat.js';

function pad(index, start = false) {
  const buttons = Array.from({ length: 17 }, () => ({ pressed: false, value: 0 }));
  buttons[9] = { pressed: start, value: start ? 1 : 0 };

  return { index, id: `Pad ${index}`, connected: true, mapping: 'standard', buttons, axes: [] };
}

describe('the second seat', () => {
  it('goes to the first pad whose START goes down while it waits', () => {
    const seat = createPartnerSeat();
    const onJoin = vi.fn();
    seat.wait(onJoin);
    expect(seat.watch([pad(0), pad(1)])).toBe(false);
    expect(seat.watch([pad(0), pad(1, true)])).toBe(true);
    expect(onJoin).toHaveBeenCalledWith({ kind: 'pad', key: padKey(pad(1)), name: 'Pad 1' });
    expect(seat.padOf([pad(0), pad(1)])).toMatchObject({ index: 1 });
  });

  it('takes no pad whose START was already down as it began to wait', () => {
    const seat = createPartnerSeat();
    seat.wait(() => {});
    seat.watch([pad(0, true)]);
    seat.watch([pad(0, true)]);
    expect(seat.device).toBeNull();
  });

  it('tells phone pads apart by name, as none has a slot of its own', () => {
    const seat = createPartnerSeat();
    seat.wait(() => {});
    const phone = (slot, start) => ({ ...pad(-1, start), id: `Phone pad ${slot}` });
    seat.watch([phone(1), phone(2)]);
    seat.watch([phone(1), phone(2, true)]);
    expect(seat.padOf([phone(1), phone(2)]).id).toBe('Phone pad 2');
  });

  it('stays empty in a run for one, and backing out gives the seat up', () => {
    const seat = createPartnerSeat();
    expect(seat.watch([pad(0, false)])).toBe(false);
    seat.watch([pad(0, true)]);
    expect(seat.device).toBeNull();
    seat.wait(() => {});
    seat.leave();
    expect(seat.waiting).toBe(false);
  });
});

describe('a keyboard shared by two', () => {
  const game = { input: { own: 'player' }, coop: { input: { own: 'partner' } } };

  it('gives the arrows and the keys round them to Player 2', () => {
    const seat = createPartnerSeat();
    seat.take({ kind: 'keys' });
    expect(keyTarget('ArrowLeft', { game, seat })).toEqual({
      input: game.coop.input,
      action: 'left',
    });
    expect(keyTarget('Comma', { game, seat })).toEqual({ input: game.coop.input, action: 'light' });
    expect(keyTarget('KeyA', { game, seat })).toEqual({ input: game.input, action: 'left' });
    expect(keyTarget('KeyJ', { game, seat })).toEqual({ input: game.input, action: 'light' });
  });

  it('leaves every key to Player 1 when Player 2 has a pad', () => {
    const seat = createPartnerSeat();
    seat.take({ kind: 'pad', key: '0:Pad' });
    expect(keyTarget('ArrowLeft', { game, seat })).toEqual({ input: game.input, action: 'left' });
    expect(keyTarget('Comma', { game, seat })).toBeNull();
  });
});
