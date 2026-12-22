import { describe, expect, it } from 'vitest';
import { Controls, rollSide } from '../../../src/input/controls.js';

const SECOND = 1;

function controls(pads = []) {
  const pad = { flight: () => pads.shift() ?? null, menu: () => [] };

  return new Controls(pad);
}

const press = (hands, code, isFlying = true) => hands.keyDown({ code }, isFlying);

describe('one stick, one burner and a list of presses', () => {
  it('steers by the keys held, and burns while Shift is down', () => {
    const hands = controls();
    press(hands, 'ArrowRight');
    press(hands, 'ShiftLeft');
    const flight = hands.flight(SECOND);

    expect(flight).toMatchObject({ device: 'keys', isSteered: true, burner: true });
    expect(flight.x).toBeGreaterThan(0.9);
    hands.keyUp({ code: 'ShiftLeft' });
    expect(hands.flight(SECOND).burner).toBe(false);
  });

  it('hands each press over once, and none for a key that repeats', () => {
    const hands = controls();
    press(hands, 'KeyF');
    hands.keyDown({ code: 'KeyF', repeat: true }, true);

    expect(hands.flight(0).actions).toEqual(['fire']);
    expect(hands.flight(0).actions).toEqual([]);
  });

  it('reads the touch stick with y up, and forgets it as the page is left', () => {
    const hands = controls();
    hands.lean(0.5, -2);
    hands.burn(true);
    expect(hands.flight(0)).toMatchObject({ x: 0.5, y: 1, burner: true, device: 'touch' });
    hands.letGo();
    expect(hands.flight(0)).toMatchObject({ x: 0, y: 0, burner: false });
  });

  it('starts with the device of the page, so the first words are the right ones', () => {
    const pad = { flight: () => null, menu: () => [] };

    expect(new Controls(pad, { device: 'touch' }).device).toBe('touch');
    expect(new Controls(pad).device).toBe('mouse');
  });

  it('lets go of the stick and the boost of a gamepad that goes away', () => {
    const hands = controls([{ x: 1, y: 0, burner: true, presses: [] }]);
    expect(hands.flight(0)).toMatchObject({ x: 1, burner: true, device: 'pad' });

    expect(hands.flight(0)).toMatchObject({ x: 0, burner: false });
  });

  it('rolls the way asked, or the way the stick leans', () => {
    expect(rollSide('rollRight', { x: -1 })).toBe(1);
    expect(rollSide('roll', { x: -0.4 })).toBe(-1);
    expect(rollSide('roll', { x: 0 })).toBe(1);
  });
});
