import { describe, expect, it, vi } from 'vitest';
import { createDecodedImages } from '../../../src/boot/decoded-images.js';

class FakeImage extends EventTarget {}

const SAFARI = { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) Safari/604.1' };

// a copy of every picture was kept beside it as a bitmap, and Safari turned each to the screen's
// format on every draw: a road of thousands ran at two frames a second and heated the phone
describe('a phone that ran hot on a road of many pictures', () => {
  it('keeps no second copy of a picture in Safari', async () => {
    const createImageBitmap = vi.fn(async () => ({}));
    const images = createDecodedImages({ Image: FakeImage, navigator: SAFARI, createImageBitmap });
    const image = images.createImage();
    image.dispatchEvent(new Event('load'));
    await new Promise((resolve) => setTimeout(resolve, 0));

    expect(createImageBitmap).not.toHaveBeenCalled();
  });

  it("leaves Safari's canvas to draw the picture itself", () => {
    const images = createDecodedImages({ Image: FakeImage, navigator: SAFARI });
    const drawImage = vi.fn();
    const context = images.drawFromBitmaps({ drawImage });

    expect(context.drawImage).toBe(drawImage);
  });
});
