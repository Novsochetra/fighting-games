// @vitest-environment happy-dom
import { describe, expect, it, vi } from 'vitest';
import { createQrReader, readPixels } from '../../src/qr-reader.js';

function fakeDetector(formats, found) {
  const BarcodeDetector = vi.fn(function FakeDetector(options) {
    this.options = options;
    this.detect = vi.fn(async () => found);
  });
  BarcodeDetector.getSupportedFormats = async () => formats;

  return BarcodeDetector;
}

function fakeCanvas() {
  const blank = (_x, _y, width, height) => ({
    data: new Uint8ClampedArray(width * height * 4).fill(255),
    width,
    height,
  });
  const context = { drawImage: vi.fn(), getImageData: vi.fn(blank) };
  const canvas = { getContext: () => context };
  const document = { createElement: () => canvas };

  return { canvas, context, document };
}

describe('the reader a scan uses', () => {
  it('is the browser’s own where it reads QR codes', async () => {
    const BarcodeDetector = fakeDetector(['ean_13', 'qr_code'], [{ rawValue: 'hello' }]);
    const reader = await createQrReader({ BarcodeDetector, document });

    expect(await reader.read({})).toBe('hello');
    expect(BarcodeDetector.mock.instances[0].options).toEqual({ formats: ['qr_code'] });
  });

  it('reads nothing from a frame with no code in it', async () => {
    const reader = await createQrReader({ BarcodeDetector: fakeDetector(['qr_code'], []) });

    expect(await reader.read({})).toBeNull();
  });

  it('is jsQR where the browser reads no QR codes, as on iPhone', async () => {
    const { canvas, context, document: fakeDocument } = fakeCanvas();
    const BarcodeDetector = fakeDetector(['ean_13'], []);
    const reader = await createQrReader({ BarcodeDetector, document: fakeDocument });

    await reader.read({ videoWidth: 1280, videoHeight: 720 });

    expect(BarcodeDetector).not.toHaveBeenCalled();
    expect(context.drawImage).toHaveBeenCalledWith(expect.anything(), 0, 0, 640, 360);
    expect(canvas).toMatchObject({ width: 640, height: 360 });
  });

  it('keeps a small frame as it is', async () => {
    const { context, document: fakeDocument } = fakeCanvas();
    const reader = await createQrReader({ document: fakeDocument });

    await reader.read({ videoWidth: 320, videoHeight: 240 });

    expect(context.drawImage).toHaveBeenCalledWith(expect.anything(), 0, 0, 320, 240);
  });

  it('asks jsQR for dark codes on light only, as a screen shows them', () => {
    const jsQR = vi.fn(() => ({ data: 'text' }));
    const image = { data: new Uint8ClampedArray(4), width: 1, height: 1 };

    expect(readPixels(jsQR, image)).toBe('text');
    expect(jsQR).toHaveBeenCalledWith(image.data, 1, 1, { inversionAttempts: 'dontInvert' });
    expect(readPixels(() => null, image)).toBeNull();
  });
});
