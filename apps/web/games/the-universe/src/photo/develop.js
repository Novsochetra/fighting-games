const JPEG_QUALITY = 0.95;

// the graphics chip counts rows from the bottom, a picture from the top
export function turnOver(pixels, width, height) {
  const rowBytes = width * 4;
  const spare = new Uint8Array(rowBytes);

  for (let top = 0, bottom = height - 1; top < bottom; top++, bottom--) {
    const upper = pixels.subarray(top * rowBytes, (top + 1) * rowBytes);
    const lower = pixels.subarray(bottom * rowBytes, (bottom + 1) * rowBytes);
    spare.set(upper);
    upper.set(lower);
    lower.set(spare);
  }

  return pixels;
}

export function develop({ pixels, width, height, caption }) {
  const canvas = new OffscreenCanvas(width, height);
  const context = canvas.getContext('2d', { alpha: false });
  const upright = new Uint8ClampedArray(turnOver(pixels, width, height).buffer);

  context.putImageData(new ImageData(upright, width, height), 0, 0);
  if (caption) {
    context.drawImage(caption, 0, height - caption.height);
  }

  return canvas.convertToBlob({ type: 'image/jpeg', quality: JPEG_QUALITY });
}

export async function asPng(blob) {
  const picture = await createImageBitmap(blob);
  const canvas = new OffscreenCanvas(picture.width, picture.height);
  canvas.getContext('2d').drawImage(picture, 0, 0);

  return canvas.convertToBlob({ type: 'image/png' });
}
