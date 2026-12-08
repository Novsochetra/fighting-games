import { cameraFailure, closeCamera, openCamera } from './camera.js';
import { createQrReader } from './qr-reader.js';
import { startScanLoop } from './scan-loop.js';
import { createScanView } from './scan-view.js';

// a scan closed while the camera starts lets go of it the moment it comes, so it never stays on
// behind the game
async function startCamera(window, view, scan) {
  const stream = await openCamera(window.navigator);
  scan.stream = stream;

  if (scan.closed) {
    closeCamera(stream);
  } else {
    view.video.srcObject = stream;
  }
}

async function startScan(window, view, scan) {
  const [, reader] = await Promise.all([startCamera(window, view, scan), createQrReader(window)]);

  if (scan.closed) {
    return null;
  }

  await view.video.play();

  return reader;
}

function createScan(view) {
  const scan = { closed: false, stream: null, stopLoop: () => {} };

  // true only the first time, so whatever ends a scan after that changes nothing
  scan.end = () => {
    if (scan.closed) {
      return false;
    }

    scan.closed = true;
    scan.stopLoop();
    closeCamera(scan.stream);
    view.root.remove();

    return true;
  };

  return scan;
}

// opens the camera over `host` and reads QR codes until `accept` takes one (it gives back what the
// game wants of the text, or null), then closes and calls `onFound` with that. `onClose` hears why a
// scan ended any other way: 'cancelled', 'blocked', 'no-camera' or 'failed'
export function openQrScan({ window, host, words, handlers }) {
  const { accept, onFound, onClose } = handlers;
  let scan = null;

  const close = (reason) => scan.end() && onClose(reason);
  const found = (value) => scan.end() && onFound(value);

  const view = createScanView(window.document, { words, onCancel: () => close('cancelled') });
  scan = createScan(view);
  host.append(view.root);
  view.cancel.focus();

  const read = (reader) => {
    if (reader && !scan.closed) {
      scan.stopLoop = startScanLoop({
        video: view.video,
        reader,
        timer: window,
        handlers: { accept, onFound: found, onMiss: () => view.say(words.notThis) },
      });
    }
  };

  startScan(window, view, scan).then(read, (error) => close(cameraFailure(error)));

  return { close: () => close('cancelled') };
}
