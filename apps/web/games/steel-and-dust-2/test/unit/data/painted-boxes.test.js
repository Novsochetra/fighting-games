import { describe, expect, it } from 'vitest';
import { PAINTED_BOXES } from '../../../src/data/backdrops/painted-boxes/index.js';
import { paintedBoxes } from '../../support/painted-boxes.js';

describe("the painted part of each layer's picture", () => {
  it('is as the pictures are: after a change run `node tools/painted_boxes.js`', () => {
    expect(PAINTED_BOXES).toEqual(paintedBoxes());
  });
});
