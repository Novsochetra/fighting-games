import { describe, expect, it, vi } from 'vitest';
import { cameraFailure, canOpenCamera, closeCamera, openCamera } from '../../src/camera.js';
import { fakeStream } from '../support/fake-camera.js';

describe('the camera a scan uses', () => {
  it('is there only where the browser can open one', () => {
    expect(canOpenCamera({ mediaDevices: { getUserMedia: () => {} } })).toBe(true);
    expect(canOpenCamera({ mediaDevices: undefined })).toBe(false);
    expect(canOpenCamera({})).toBe(false);
    expect(canOpenCamera(undefined)).toBe(false);
  });

  it('is the one on the back, with no sound', async () => {
    const getUserMedia = vi.fn(async () => 'stream');

    expect(await openCamera({ mediaDevices: { getUserMedia } })).toBe('stream');
    expect(getUserMedia).toHaveBeenCalledWith({
      video: { facingMode: { ideal: 'environment' } },
      audio: false,
    });
  });

  it('is let go of, light and all, once closed', () => {
    const stream = fakeStream();

    closeCamera(stream);
    closeCamera(null);

    expect(stream.track.stop).toHaveBeenCalledTimes(1);
  });

  it('says why it did not start', () => {
    expect(cameraFailure({ name: 'NotAllowedError' })).toBe('blocked');
    expect(cameraFailure({ name: 'SecurityError' })).toBe('blocked');
    expect(cameraFailure({ name: 'NotFoundError' })).toBe('no-camera');
    expect(cameraFailure({ name: 'NotReadableError' })).toBe('no-camera');
    expect(cameraFailure(new TypeError('no'))).toBe('failed');
    expect(cameraFailure(undefined)).toBe('failed');
  });
});
