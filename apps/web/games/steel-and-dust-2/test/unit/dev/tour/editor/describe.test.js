import { describe, expect, it } from 'vitest';

import { describeStep, nameOf, tagOf } from '../../../../../dev/tour/src/editor/describe.js';
import { BENG_MEALEA } from '../../../../../src/data/missions/specs/24-beng-mealea.js';
import { PREAH_KHAN } from '../../../../../src/data/missions/specs/23-preah-khan.js';

const SPEC = {
  zones: [
    {
      dress: [
        [630, 'egret'],
        [24, 'pedestal', 'behind'],
        [540, 'frog', 'top'],
      ],
      blocks: [[10, 60, 80, 64]],
      hollows: [[16, 64, 24]],
    },
  ],
};
const LABELS = ['The Moat'];
const ref = (list, index) => ({ zone: 0, list, index });
const set = (list, index, path, value) => ({ op: 'set', ...ref(list, index), path, value });

describe('the words for an edit', () => {
  it('names a thing by its zone and its piece', () => {
    expect(nameOf(SPEC, ref('dress', 0), LABELS)).toBe('The Moat · egret');
    expect(nameOf(SPEC, ref('dress', 0), [])).toBe('Zone 1 · egret');
  });

  it('names a fence by its look, and a plain one, whatever else is said of it, a fence', () => {
    const fencesOf = (spec) =>
      spec.zones.flatMap(({ fences = [] }, zone) =>
        fences.map((_, index) => nameOf(spec, { zone, list: 'fences', index }, LABELS)),
      );
    const looked = { zones: [{ fences: [[40, 0, { look: 'gate' }]] }] };

    expect(new Set(fencesOf(BENG_MEALEA).map((name) => name.split(' · ')[1]))).toEqual(
      new Set(['fence']),
    );
    expect(fencesOf(PREAH_KHAN)[0]).toBe('The Moat · gate');
    expect(fencesOf(looked)).toEqual(['The Moat · gate']);
  });

  it('says what each step did, in the fields its zone writes', () => {
    expect(describeStep(SPEC, [set('dress', 0, [0], 655), set('dress', 0, [2], 6)], LABELS)).toBe(
      'The Moat · egret: x 630 → 655, rise none → 6',
    );
    expect(describeStep(SPEC, [set('dress', 1, [2], null)], LABELS)).toBe(
      'The Moat · pedestal: in front, not behind',
    );
    expect(describeStep(SPEC, [set('dress', 0, [2], 'behind')], LABELS)).toBe(
      'The Moat · egret: set behind',
    );
    expect(describeStep(SPEC, [set('blocks', 0, [0], 15), set('blocks', 0, [1], 65)], LABELS)).toBe(
      'The Moat · block: from 10 → 15, to 60 → 65',
    );
    expect(describeStep(SPEC, [set('hollows', 0, [2], 16)], LABELS)).toBe(
      'The Moat · hollow: underside 24 → 16',
    );
    expect(describeStep(SPEC, [{ op: 'remove', ...ref('dress', 0) }], LABELS)).toBe(
      'The Moat · egret: deleted',
    );
    expect(
      describeStep(SPEC, [{ op: 'copy', ...ref('dress', 0), value: [646, 'egret'] }], LABELS),
    ).toBe('The Moat · egret: copied to x 646');
  });

  it('tags the picked thing with its place, and its height when it has one', () => {
    expect(tagOf(SPEC, ref('dress', 0))).toBe('egret · x 630 · rise 0');
    expect(tagOf(SPEC, ref('dress', 2))).toBe('frog · x 540 · rise 0');
  });
});
