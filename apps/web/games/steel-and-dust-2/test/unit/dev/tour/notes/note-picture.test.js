import { describe, expect, it } from 'vitest';

import { markedPicture } from '../../../../../dev/tour/src/notes/note-picture.js';
import { VIEW_WIDTH } from '../../../../../src/config.js';

function fakeCanvas(drawn) {
  const context = {
    drawImage: (image) => drawn.push(['picture', image.width]),

    strokeRect(...rect) {
      drawn.push([this.strokeStyle, this.lineWidth, ...rect]);
    },
  };
  const canvas = {
    ownerDocument: { createElement: () => fakeCanvas(drawn) },
    getContext: () => context,
    toDataURL: (type) => `data:${type}`,
  };

  return canvas;
}

describe('the picture of a note', () => {
  it("copies the game's picture and draws round the box, at the picture's own size", () => {
    const drawn = [];
    const picture = Object.assign(fakeCanvas(drawn), { width: VIEW_WIDTH * 2, height: 432 });
    const area = { left: 10, top: 20, width: 30, height: 40 };

    const address = markedPicture(picture, area, { bright: 'cream', dark: 'night' });

    expect(address).toBe('data:image/png');
    // the box is at 20, 40 and 60 by 80 there; each line lies wholly outside it
    expect(drawn).toEqual([
      ['picture', VIEW_WIDTH * 2],
      ['night', 6, 17, 37, 66, 86],
      ['cream', 3, 18.5, 38.5, 63, 83],
    ]);
  });
});
