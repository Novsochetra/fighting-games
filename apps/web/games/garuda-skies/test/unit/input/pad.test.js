import { describe, expect, it } from 'vitest';
import { createPad } from '../../../src/input/pad.js';

function gamepad() {
  const pad = {
    connected: true,
    mapping: 'standard',
    axes: [0, 0],
    buttons: Array.from({ length: 16 }, () => ({ pressed: false, value: 0 })),
  };
  const hold = (index, isHeld = true) => {
    pad.buttons[index] = { pressed: isHeld, value: Number(isHeld) };
  };

  return { pad, hold, release: (index) => hold(index, false) };
}

const handsOn = (...pads) => createPad({ getGamepads: () => pads });

describe('the gamepad of a jet', () => {
  it.each([
    ['none plugged in', { getGamepads: () => [null, null] }],
    ['no gamepads on the device', {}],
    [
      'only one with a layout of its own',
      { getGamepads: () => [{ ...gamepad().pad, mapping: '' }] },
    ],
  ])('reads as nothing with %s', (_case, navigator) => {
    const hands = createPad(navigator);

    expect(hands.flight()).toBeNull();
    expect(hands.menu()).toEqual([]);
  });

  it('leans the stick with y up, past a small dead zone', () => {
    const { pad } = gamepad();
    const hands = handsOn(pad);
    pad.axes = [0.5, -1];
    expect(hands.flight()).toMatchObject({ x: 0.5, y: 1 });

    pad.axes = [0.13, -0.13];
    const still = hands.flight();
    expect(still.x).toBe(0);
    expect(still.y).toBeCloseTo(0);

    pad.axes = [-0.14, 0.14];
    expect(hands.flight()).toMatchObject({ x: -0.14, y: -0.14 });
  });

  it.each([6, 7])('burns for as long as trigger %i is held', (trigger) => {
    const { pad, hold, release } = gamepad();
    const hands = handsOn(pad);
    hold(trigger);
    expect(hands.flight()).toMatchObject({ burner: true, presses: [] });
    expect(hands.flight().burner).toBe(true);

    release(trigger);
    expect(hands.flight().burner).toBe(false);
  });

  it.each([
    [0, 'roll'],
    [1, 'roll'],
    [2, 'fire'],
    [3, 'view'],
    [4, 'rollLeft'],
    [5, 'fire'],
    [9, 'pause'],
  ])('takes button %i as %s, once for each press', (button, action) => {
    const { pad, hold, release } = gamepad();
    const hands = handsOn(pad);
    hold(button);

    expect(hands.flight().presses).toEqual([action]);
    expect(hands.flight().presses).toEqual([]);
    release(button);
    hands.flight();
    hold(button);
    expect(hands.flight().presses).toEqual([action]);
  });

  it.each([
    [0, { type: 'accept' }],
    [1, { type: 'back' }],
    [4, { type: 'cycle', by: -1 }],
    [5, { type: 'cycle', by: 1 }],
    [9, { type: 'accept' }],
  ])('takes button %i on a menu as %o, once', (button, event) => {
    const { pad, hold } = gamepad();
    const hands = handsOn(pad);
    hold(button);

    expect(hands.menu()).toEqual([event]);
    expect(hands.menu()).toEqual([]);
  });

  it.each([
    ['d-pad up', 12, { type: 'go', x: 0, y: -1 }],
    ['d-pad down', 13, { type: 'go', x: 0, y: 1 }],
    ['d-pad left', 14, { type: 'go', x: -1, y: 0 }],
    ['d-pad right', 15, { type: 'go', x: 1, y: 0 }],
  ])('moves a menu by the %s', (_name, button, event) => {
    const { pad, hold } = gamepad();
    hold(button);

    expect(handsOn(pad).menu()).toEqual([event]);
  });

  it('repeats a held direction, after a wait and then faster', () => {
    const { pad } = gamepad();
    const hands = handsOn(pad);
    pad.axes = [0, 1];
    const stepped = Array.from({ length: 40 }, (_, i) => [i + 1, hands.menu().length])
      .filter(([, events]) => events)
      .map(([tick]) => tick);

    expect(stepped).toEqual([1, 19, 26, 33, 40]);
  });

  it('does not fire in flight a button still held from the menu', () => {
    const { pad, hold } = gamepad();
    const hands = handsOn(pad);
    hold(0);
    hands.menu();

    expect(hands.flight().presses).toEqual([]);
  });
});
