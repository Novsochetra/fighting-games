// a frame is read at this width at most: a QR code on a screen across the room still has pixels
// enough, and jsQR's time grows with every pixel it looks at
const READ_WIDTH = 640;

async function readsQrItself(BarcodeDetector) {
  const formats = await BarcodeDetector?.getSupportedFormats?.().catch(() => []);

  return Boolean(formats?.includes('qr_code'));
}

function nativeReader(detector) {
  return {
    async read(video) {
      const [found] = await detector.detect(video);

      return found?.rawValue ?? null;
    },
  };
}

export function readPixels(jsQR, { data, width, height }) {
  return jsQR(data, width, height, { inversionAttempts: 'dontInvert' })?.data ?? null;
}

function frameSize(video) {
  const scale = Math.min(1, READ_WIDTH / video.videoWidth);

  return {
    width: Math.round(video.videoWidth * scale),
    height: Math.round(video.videoHeight * scale),
  };
}

function pixelReader(document, jsQR) {
  const canvas = document.createElement('canvas');
  const context = canvas.getContext('2d', { willReadFrequently: true });

  return {
    async read(video) {
      const { width, height } = frameSize(video);
      Object.assign(canvas, { width, height });
      context.drawImage(video, 0, 0, width, height);

      return readPixels(jsQR, context.getImageData(0, 0, width, height));
    },
  };
}

// Chrome on Android reads QR codes itself, far faster than a script can; Safari has no reader of its
// own, so it gets jsQR, loaded only when a scan starts, as most players never scan
export async function createQrReader(window) {
  if (await readsQrItself(window.BarcodeDetector)) {
    return nativeReader(new window.BarcodeDetector({ formats: ['qr_code'] }));
  }

  const { default: jsQR } = await import('./vendor/jsqr.js');

  return pixelReader(window.document, jsQR);
}
