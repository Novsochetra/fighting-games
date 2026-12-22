import { describe, expect, it } from 'vitest';

import { formPlace } from '../../../../../dev/tour/src/notes/form-place.js';

const form = { width: 200, height: 100 };
const layer = { width: 800, height: 450 };
const place = (box) => formPlace({ box: { width: 50, height: 40, ...box }, form, layer });

describe("where a note's form stands", () => {
  it('is under the box, and over it where there is no room under it', () => {
    expect(place({ left: 100, top: 50 })).toEqual({ left: 100, top: 98 });
    expect(place({ left: 100, top: 380 })).toEqual({ left: 100, top: 272 });
  });

  it('stays in the layer at its right edge, and with a box as tall as it', () => {
    expect(place({ left: 780, top: 50 }).left).toBe(600);
    expect(place({ left: 0, top: 0, height: 450 }).top).toBe(0);
  });
});
