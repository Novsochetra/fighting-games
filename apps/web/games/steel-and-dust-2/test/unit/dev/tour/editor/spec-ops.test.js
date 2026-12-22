import { describe, expect, it } from 'vitest';

import {
  applyOp,
  applyOps,
  joinSteps,
  specFingerprint,
  withValue,
} from '../../../../../dev/tour/src/editor/spec-ops.js';

const SPEC = {
  name: 'Road',
  zones: [
    {
      label: 'Yard',
      dress: [
        [630, 'egret'],
        [24, 'pedestal', 'behind'],
      ],
      platforms: [{ at: 488, width: 88, top: 0, kind: 'raft' }],
      fences: [300],
    },
  ],
};

const set = (list, index, path, value) => ({ op: 'set', zone: 0, list, index, path, value });

describe('a step of a scene edit', () => {
  it('sets a field of a list entry, an object entry or a bare number, leaving the spec as it was', () => {
    const edited = applyOps(SPEC, [
      set('dress', 0, [0], 655),
      set('platforms', 0, ['top'], 12),
      set('fences', 0, [], 310),
    ]);

    expect(edited.zones[0].dress[0]).toEqual([655, 'egret']);
    expect(edited.zones[0].platforms[0]).toEqual({ at: 488, width: 88, top: 12, kind: 'raft' });
    expect(edited.zones[0].fences).toEqual([310]);
    expect(SPEC.zones[0].dress[0]).toEqual([630, 'egret']);
  });

  it('adds a field, and takes the last one away with null', () => {
    expect(withValue([630, 'egret'], [2], 6)).toEqual([630, 'egret', 6]);
    expect(withValue([24, 'pedestal', 'behind'], [2], null)).toEqual([24, 'pedestal']);
    expect(withValue({ at: 1, rise: 4 }, ['rise'], null)).toEqual({ at: 1 });
    expect(() => withValue([24, 'pedestal', 'behind'], [1], null)).toThrow(/last field/);
  });

  it('removes an entry, and puts a copy in after the one it copies', () => {
    const copied = applyOp(SPEC, {
      op: 'copy',
      zone: 0,
      list: 'dress',
      index: 0,
      value: [646, 'egret'],
    });
    const removed = applyOp(copied, { op: 'remove', zone: 0, list: 'dress', index: 0 });

    expect(copied.zones[0].dress.map(([x]) => x)).toEqual([630, 646, 24]);
    expect(removed.zones[0].dress.map(([x]) => x)).toEqual([646, 24]);
  });

  it('refuses an entry that is not there', () => {
    expect(() => applyOp(SPEC, set('dress', 9, [0], 1))).toThrow(/no entry at zones\/0\/dress\/9/);
  });
});

describe('the steps a save sends', () => {
  it('joins moves of one field side by side into the last, and no others', () => {
    const steps = [
      set('dress', 0, [0], 631),
      set('dress', 0, [0], 632),
      set('dress', 0, [2], 4),
      { op: 'remove', zone: 0, list: 'dress', index: 1 },
      set('dress', 0, [0], 640),
    ];

    expect(joinSteps(steps)).toEqual([steps[1], steps[2], steps[3], steps[4]]);
  });
});

describe('a spec fingerprint', () => {
  it('tells a spec from one with any change', () => {
    expect(specFingerprint(SPEC)).toBe(specFingerprint(structuredClone(SPEC)));
    expect(specFingerprint(applyOp(SPEC, set('fences', 0, [], 301)))).not.toBe(
      specFingerprint(SPEC),
    );
  });
});
