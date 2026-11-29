import { describe, expect, it } from 'vitest';
import { isButtonName } from '../../../../../packages/phone-pad/src/buttons.js';
import { skinProblems } from '../../../../../packages/touch-pad/src/skin-check.js';
import { PHONE_PAD } from '../../../src/data/skins/phone.js';

const inputsOf = (layout) =>
  layout.items.flatMap((item) =>
    item.kind === 'button' ? item.inputs : Object.values(item.inputs),
  );

describe('the phone pad skin', () => {
  it('is a skin the touch pad can draw', () => {
    expect(skinProblems(PHONE_PAD)).toEqual([]);
  });

  it('gives only buttons of the standard pad, which the game reads as any pad', () => {
    for (const layout of Object.values(PHONE_PAD.layouts)) {
      expect(inputsOf(layout).filter((input) => !isButtonName(input))).toEqual([]);
    }
  });

  it('gives each move the button the gamepad reader plays it from, and START to pause', () => {
    const buttonOf = Object.fromEntries(
      PHONE_PAD.layouts.landscape.items.map((item) => [item.id, item.inputs]),
    );

    expect(buttonOf).toMatchObject({
      jump: ['a'],
      dash: ['b'],
      light: ['x'],
      heavy: ['y'],
      ult: ['r'],
      start: ['start'],
    });
  });
});
