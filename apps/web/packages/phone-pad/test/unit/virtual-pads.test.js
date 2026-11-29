import { describe, expect, it } from 'vitest';
import { firstStandardPad, isDown } from '../../../input/src/gamepad.js';
import { BUTTON_INDEX, withButton } from '../../src/buttons.js';
import { createPhonePads, withPhonePads } from '../../src/virtual-pads.js';

const mask = (...names) => names.reduce((held, name) => withButton(held, name, true), 0);
const downOf = (pad) => Object.keys(BUTTON_INDEX).filter((name) => isDown(pad, BUTTON_INDEX[name]));

describe('phones as gamepads', () => {
  it('read as a standard pad holding what the phone holds', () => {
    const pads = createPhonePads({ now: () => 5 });
    pads.set(1, mask('a', 'left'));

    const [pad] = pads.read();

    expect(pad).toMatchObject({ id: 'Phone pad 1', connected: true, mapping: 'standard' });
    expect(downOf(pad)).toEqual(['a', 'left']);
    expect(pad.axes).toEqual([0, 0, 0, 0]);
  });

  it('show a tap let go before the game read once, then let it go', () => {
    const pads = createPhonePads();
    pads.set(1, mask('a'));
    pads.set(1, 0);

    expect(downOf(pads.read()[0])).toEqual(['a']);
    expect(downOf(pads.read()[0])).toEqual([]);
  });

  it('keep a pad in hand first, so a game reading one pad reads it', () => {
    const phones = createPhonePads();
    phones.set(1, mask('b'));
    const realPad = { id: 'real', connected: true, mapping: 'standard', buttons: [], axes: [] };
    const navigator = withPhonePads({ getGamepads: () => [null, realPad] }, phones);

    expect(firstStandardPad(navigator.getGamepads()).id).toBe('real');
    expect(firstStandardPad(withPhonePads({}, phones).getGamepads()).id).toBe('Phone pad 1');
  });

  it('forget a phone once it goes', () => {
    const pads = createPhonePads();
    pads.set(2, mask('start'));
    pads.drop(2);

    expect(pads.read()).toEqual([]);
  });
});
