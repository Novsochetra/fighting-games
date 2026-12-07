// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { openQrScan } from '../../src/qr-scan.js';
import { readPixels } from '../../src/qr-reader.js';
import jsQR from '../../src/vendor/jsqr.js';
import { fakeNavigator, fakeVideo, showFrame } from '../support/fake-camera.js';
import { qrPixels } from '../support/qr-pixels.js';

const LINK = 'https://arcade.example/games/steel-and-dust/?code=XYZ234';
const WORDS = { title: 'Scan', hint: 'Point at the code', cancel: 'Cancel', notThis: 'Not ours' };

const codeOf = (text) => new URL(text).searchParams.get('code');

// the camera shows `image` from its first frame, read through a canvas as Safari's would be
function cameraShowing(image) {
  const context = { drawImage: vi.fn(), getImageData: () => image };
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue(context);
}

function startScanning() {
  const { navigator, camera } = fakeNavigator();
  const handlers = { accept: (text) => codeOf(text), onFound: vi.fn(), onClose: vi.fn() };
  const fakeWindow = { document, navigator, setTimeout, clearTimeout };
  const scan = openQrScan({ window: fakeWindow, host: document.body, words: WORDS, handlers });
  const video = document.querySelector('.qr-scan-video');
  fakeVideo(video);

  return { scan, camera, video, ...handlers };
}

const scanView = () => document.querySelector('.qr-scan');

describe('scanning a QR code with the camera', () => {
  beforeEach(() => {
    document.body.replaceChildren();
    vi.useFakeTimers();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it('reads the live service’s pad link with jsQR, as on iPhone', () => {
    expect(readPixels(jsQR, qrPixels(LINK))).toBe(LINK);
  });

  it('finds the code on the camera, then closes and lets go of it', async () => {
    const image = qrPixels(LINK);
    cameraShowing(image);
    const { camera, video, onFound, onClose } = startScanning();
    showFrame(video, image);

    expect(document.activeElement).toBe(document.querySelector('.qr-scan-cancel'));

    camera.allow();
    await vi.advanceTimersByTimeAsync(500);

    expect(video.srcObject).toBe(camera.stream);
    expect(onFound).toHaveBeenCalledExactlyOnceWith('XYZ234');
    expect(onClose).not.toHaveBeenCalled();
    expect(camera.stream.track.stop).toHaveBeenCalled();
    expect(scanView()).toBeNull();
  });

  it('says so of a QR code it will not take, and keeps looking', async () => {
    const image = qrPixels('https://elsewhere.example/');
    cameraShowing(image);
    const { camera, video, onFound } = startScanning();
    showFrame(video, image);

    camera.allow();
    await vi.advanceTimersByTimeAsync(500);

    expect(onFound).not.toHaveBeenCalled();
    expect(document.querySelector('.qr-scan-hint').textContent).toBe('Not ours');
  });

  it('closes and says why when the player keeps the camera off', async () => {
    const { camera, onClose } = startScanning();

    camera.refuse('NotAllowedError');
    await vi.advanceTimersByTimeAsync(0);

    expect(onClose).toHaveBeenCalledExactlyOnceWith('blocked');
    expect(scanView()).toBeNull();
  });

  it('lets go of a camera that comes after the scan was cancelled', async () => {
    const { camera, onClose } = startScanning();

    document.querySelector('.qr-scan-cancel').click();
    camera.allow();
    await vi.advanceTimersByTimeAsync(500);

    expect(onClose).toHaveBeenCalledExactlyOnceWith('cancelled');
    expect(camera.stream.track.stop).toHaveBeenCalled();
    expect(scanView()).toBeNull();
  });

  it('is closed by the game once, whatever closes it after', async () => {
    const { scan, camera, onClose } = startScanning();
    camera.allow();
    await vi.advanceTimersByTimeAsync(0);

    scan.close();
    scan.close();

    expect(onClose).toHaveBeenCalledTimes(1);
    expect(camera.stream.track.stop).toHaveBeenCalledTimes(1);
  });
});
