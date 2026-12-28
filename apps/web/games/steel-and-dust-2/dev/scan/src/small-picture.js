import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';

// the game draws each of its pixels as a block of canvas pixels: the block's first one is the pixel,
// and a block of two colours is something drawn finer than the game's own pixels
export function shrink({ data, width }, scale) {
  const small = { width: width / scale, height: data.length / 4 / width / scale, finer: 0 };
  const pixels = new Uint8ClampedArray(small.width * small.height * 4);
  const words = new Uint32Array(data.buffer);
  const smallWords = new Uint32Array(pixels.buffer);
  for (let y = 0; y < small.height; y++) {
    for (let x = 0; x < small.width; x++) {
      const at = y * scale * width + x * scale;
      const word = words[at];
      smallWords[y * small.width + x] = word;
      if (words[at + 1] !== word || words[at + width] !== word || words[at + width + 1] !== word) {
        small.finer++;
      }
    }
  }

  return { ...small, pixels };
}

export function smallPicture(canvas) {
  const context = canvas.getContext('2d');
  const { pixels, finer } = shrink(
    context.getImageData(0, 0, canvas.width, canvas.height),
    RENDER_SCALE,
  );

  const small = canvas.ownerDocument.createElement('canvas');
  Object.assign(small, { width: VIEW_WIDTH, height: VIEW_HEIGHT });
  small.getContext('2d').putImageData(new ImageData(pixels, VIEW_WIDTH, VIEW_HEIGHT), 0, 0);

  return { png: small.toDataURL('image/png'), finer };
}
