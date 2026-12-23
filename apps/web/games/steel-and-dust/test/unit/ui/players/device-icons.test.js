import { describe, expect, it } from 'vitest';
import { deviceIcon } from '../../../../src/ui/players/device-icons.js';

const viewBox = (name) => deviceIcon(name).match(/viewBox="([^"]+)"/)[1];

describe('the device icons on Who plays?', () => {
  it('are all one size, so a seat holds still as its device changes', () => {
    const sizes = ['keyboard', 'gamepad', 'phone', 'screen', 'none'].map(viewBox);

    expect(new Set(sizes)).toEqual(new Set(['0 0 18 12']));
  });

  it('take the color of the text round them', () => {
    expect(deviceIcon('phone')).toContain('fill="currentColor"');
  });
});
