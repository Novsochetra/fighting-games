import { describe, expect, it } from 'vitest';

import { editedKeys } from '../../../../../dev/tour/src/editor/edited.js';

describe('the entries marked as edited', () => {
  it('are the ones not as written, matched like for like, so a deletion marks nothing after it', () => {
    const original = {
      zones: [
        {
          dress: [
            [1, 'a'],
            [2, 'b'],
            [3, 'c'],
          ],
        },
      ],
    };
    const current = {
      zones: [
        {
          dress: [
            [2, 'b'],
            [9, 'c'],
            [3, 'c'],
          ],
        },
      ],
    };

    expect([...editedKeys(original, current)]).toEqual(['0/dress/1']);
    expect(editedKeys(original, original).size).toBe(0);
  });
});
