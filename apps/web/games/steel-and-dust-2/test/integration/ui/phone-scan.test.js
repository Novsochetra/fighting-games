// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { openMenu, openPage } from '../../support/menu-page.js';

const GAME = 'https://arcade.example/games/steel-and-dust-2/';

// a phone like Chrome on Android: a camera on the back, and a QR reader of its own that sees
// `seen` in every frame
function phoneWithCamera(seen) {
  const track = { stop: vi.fn() };
  const getUserMedia = vi.fn(async () => ({ getTracks: () => [track] }));
  Object.defineProperty(navigator, 'mediaDevices', { value: { getUserMedia }, configurable: true });
  window.BarcodeDetector = class {
    static getSupportedFormats = async () => ['qr_code'];

    detect = async () => [{ rawValue: seen }];
  };

  return { track, getUserMedia };
}

// happy-dom's video takes no camera and plays nothing, so the test's shows a frame at once
function playFrames(video) {
  Object.defineProperties(video, {
    srcObject: { value: null, writable: true },
    readyState: { value: 4 },
    videoWidth: { value: 1280 },
    videoHeight: { value: 720 },
  });
  video.play = async () => {};
}

function openScan(seen) {
  const camera = phoneWithCamera(seen);
  const page = openPage();
  const assign = vi.spyOn(window.location, 'assign').mockImplementation(() => {});
  page.game.device.coarsePointer = true;
  page.act('join');
  document.querySelector('.phone-join-scan').click();
  playFrames(document.querySelector('.qr-scan-video'));

  return { page, camera, assign };
}

describe('a phone scanning the big screen’s QR code in the game', () => {
  beforeEach(() => {
    window.happyDOM.setURL(GAME);
    vi.useFakeTimers();
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
    delete navigator.mediaDevices;
    delete window.BarcodeDetector;
  });

  it('joins the room the code names, without leaving the game for the browser', async () => {
    const { camera, assign } = openScan(`${GAME}?code=XYZ234`);

    expect(document.querySelector('.qr-scan[role="dialog"]')).not.toBeNull();
    expect(camera.getUserMedia).toHaveBeenCalledTimes(1);

    await vi.advanceTimersByTimeAsync(500);

    expect(assign).toHaveBeenCalledExactlyOnceWith(`${GAME}?code=XYZ234`);
    expect(camera.track.stop).toHaveBeenCalled();
    expect(document.querySelector('.qr-scan')).toBeNull();
  });

  it('keeps looking past another game’s QR code', async () => {
    const { assign } = openScan('https://arcade.example/games/naga-eleven/?code=XYZ234');

    await vi.advanceTimersByTimeAsync(500);

    expect(assign).not.toHaveBeenCalled();
    expect(document.querySelector('.qr-scan-hint').textContent).toContain('not a Steel & Dust 2');
  });

  it('turns the camera off when the player goes back from the panel', async () => {
    const { page, camera } = openScan('nothing');
    await vi.advanceTimersByTimeAsync(0);

    page.act('back');

    expect(openMenu().id).toBe('m-title');
    expect(camera.track.stop).toHaveBeenCalled();
    expect(document.querySelector('.qr-scan')).toBeNull();
  });

  it('is offered only on a phone with a camera', () => {
    const page = openPage();
    page.game.device.coarsePointer = true;

    page.act('join');

    expect(document.querySelector('.phone-join-code')).not.toBeNull();
    expect(document.querySelector('.phone-join-scan')).toBeNull();
  });
});
