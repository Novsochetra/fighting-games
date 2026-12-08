// a phone points the camera on its back at the computer's screen
const BACK_CAMERA = { video: { facingMode: { ideal: 'environment' } }, audio: false };

const BLOCKED = new Set(['NotAllowedError', 'SecurityError']);
const MISSING = new Set(['NotFoundError', 'OverconstrainedError', 'NotReadableError']);

export const canOpenCamera = (navigator) => Boolean(navigator?.mediaDevices?.getUserMedia);

export const openCamera = (navigator) => navigator.mediaDevices.getUserMedia(BACK_CAMERA);

export function closeCamera(stream) {
  stream?.getTracks().forEach((track) => track.stop());
}

// why the camera did not start, in words a game can say: the player said no (or the page may not
// ask), there is no camera free to use, or something else went wrong
export function cameraFailure(error) {
  if (BLOCKED.has(error?.name)) {
    return 'blocked';
  }

  return MISSING.has(error?.name) ? 'no-camera' : 'failed';
}
