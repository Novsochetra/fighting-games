import { describe, expect, it } from 'vitest';
import { CUE_SPANS_MS } from '../../../src/data/sounds.js';
import { cuesBetween } from '../../../src/sound/cues.js';

const STANDING = {
  mode: 'ground',
  isGrounded: true,
  isFlying: false,
  isSwimming: false,
  isUnder: false,
  rise: 0,
  pace: 0,
  stride: 1,
  isPlaying: false,
  isLampOn: true,
};
const heard = (before, after) =>
  cuesBetween({ ...STANDING, ...before }, { ...STANDING, ...before, ...after });

describe('the sounds of a change', () => {
  it('are none when nothing changed', () => {
    expect(heard({}, {})).toEqual([]);
  });

  it('tell a landing from a take-off', () => {
    expect(heard({ mode: 'flight' }, { mode: 'ground' })).toEqual(['touchDown']);
    expect(heard({ mode: 'ground' }, { mode: 'flight' })).toEqual(['takeOff']);
    expect(heard({ mode: 'map' }, { mode: 'warp' })).toEqual(['warp']);
  });

  it('start the engine on boarding, and not on a zoom back to the ship', () => {
    expect(heard({ mode: 'orbit' }, { mode: 'ship' })).toEqual(['ignite']);
    expect(heard({ mode: 'map' }, { mode: 'ship' })).toEqual([]);
  });

  it('are a jump and a hard landing, not each bump of a slope', () => {
    expect(heard({}, { isGrounded: false, rise: 6 })).toEqual(['jump']);
    expect(heard({}, { isGrounded: false, rise: -0.1 })).toEqual([]);
    expect(heard({ isGrounded: false, rise: -6 }, { isGrounded: true, rise: 0 })).toEqual(['land']);
    expect(heard({ isGrounded: false, rise: -1 }, { isGrounded: true, rise: 0 })).toEqual([]);
  });

  it('are splashes into the water and out of it', () => {
    expect(heard({ rise: -6 }, { isSwimming: true })).toEqual(['splashIn']);
    expect(heard({ isSwimming: true, isUnder: true }, { isUnder: false })).toEqual(['splashOut']);
    expect(heard({ isSwimming: true }, { isSwimming: false, isFlying: true })).toEqual([
      'splashOut',
      'ignite',
    ]);
  });

  it('are one step for each half of a stride, and only while walking', () => {
    const [step] = heard({ pace: 5, stride: 3 }, { stride: 3.3 });

    expect(step).toMatch(/^step\d$/);
    expect(heard({ pace: 5, stride: 3.3 }, { stride: 3.6 })).toEqual([]);
    expect(heard({ pace: 0, stride: 3 }, { stride: 3.3 })).toEqual([]);
    expect(heard({ pace: 5, stride: 3, isFlying: true }, { stride: 3.3 })).toEqual([]);
  });

  it('answer the lamp, the time and the panels', () => {
    expect(heard({}, { isLampOn: false })).toEqual(['lamp']);
    expect(heard({}, { isPlaying: true })).toEqual(['play']);
    expect(heard({ isPanelOpen: true }, { isPanelOpen: false })).toEqual(['close']);
    expect(heard({}, { isStudying: true })).toEqual(['scan']);
  });

  it('are all in the sound file', () => {
    const strides = Array.from({ length: 12 }, (_, i) => i * Math.PI + 0.1);
    const steps = strides.flatMap((stride) => heard({ pace: 5, stride: stride - 0.2 }, { stride }));

    expect(steps.length).toBeGreaterThan(0);
    expect(steps.filter((name) => !CUE_SPANS_MS[name])).toEqual([]);
  });
});
