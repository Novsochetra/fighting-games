import { PixelContext } from './pixel-context.js';

// a canvas that paints for real, in plain numbers: whole rects and unsmoothed pictures with the
// blends the game's lights use, so a test can ask what colour a pixel ends up
export class PixelCanvas {
  constructor(width, height) {
    Object.assign(this, { width, height, data: new Float32Array(width * height * 4) });
  }

  // [red, green, blue, cover], cover 0 to 1
  pixel(x, y) {
    const at = (y * this.width + x) * 4;

    return Array.from(this.data.subarray(at, at + 4));
  }

  getContext() {
    this.context ??= new PixelContext(this);

    return this.context;
  }
}

export const createPixelCanvas = (width, height) => new PixelCanvas(width, height);
