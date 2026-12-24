import { describe, expect, it, vi } from 'vitest';
import { createDecodedImages } from '../../../src/boot/decoded-images.js';

class FakeImage extends EventTarget {}

// only Chromium's navigator has `userAgentData`
const CHROMIUM = { userAgentData: {} };

function fakeWindow(createImageBitmap, navigator = CHROMIUM) {
  return { Image: FakeImage, navigator, ...(createImageBitmap && { createImageBitmap }) };
}

const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

describe('sprites kept decoded', () => {
  it('draws a loaded sprite from its bitmap, and anything else as it is', async () => {
    const bitmap = { kind: 'bitmap' };
    const images = createDecodedImages(fakeWindow(vi.fn(async () => bitmap)));
    const draw = vi.fn();
    const context = images.drawFromBitmaps({ drawImage: draw });
    const image = images.createImage();
    const canvas = { kind: 'canvas' };
    context.drawImage(image, 1, 2);
    expect(draw).toHaveBeenLastCalledWith(image, 1, 2);
    image.dispatchEvent(new Event('load'));
    await settle();
    context.drawImage(image, 1, 2);
    expect(draw).toHaveBeenLastCalledWith(bitmap, 1, 2);
    context.drawImage(canvas, 0, 0);
    expect(draw).toHaveBeenLastCalledWith(canvas, 0, 0);
  });

  it('keeps drawing the image itself where no bitmap can be made', async () => {
    const images = createDecodedImages(
      fakeWindow(vi.fn(async () => Promise.reject(new Error('no')))),
    );
    const draw = vi.fn();
    const context = images.drawFromBitmaps({ drawImage: draw });
    const image = images.createImage();
    image.dispatchEvent(new Event('load'));
    await settle();
    context.drawImage(image, 0, 0);
    expect(draw).toHaveBeenLastCalledWith(image, 0, 0);
  });

  it('makes plain images in a browser with no bitmaps', () => {
    const withoutBitmaps = createDecodedImages(fakeWindow(null));
    expect(withoutBitmaps.createImage()).toBeInstanceOf(FakeImage);
  });

  it("makes no bitmap of a road's pictures, which are thousands", async () => {
    const createImageBitmap = vi.fn(async () => ({}));
    const { createPlainImage } = createDecodedImages(fakeWindow(createImageBitmap));
    createPlainImage().dispatchEvent(new Event('load'));
    await settle();

    expect(createImageBitmap).not.toHaveBeenCalled();
  });
});
