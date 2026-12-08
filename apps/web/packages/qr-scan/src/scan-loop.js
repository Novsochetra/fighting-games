// a phone's camera gives 30 frames a second; reading about 7 of them finds a code as soon as a
// player can tell, and leaves the phone cool
const READ_EVERY_MS = 150;

const HAVE_CURRENT_DATA = 2;

const hasFrame = (video) => video.readyState >= HAVE_CURRENT_DATA && video.videoWidth > 0;

// reads the camera's frames until one holds a code `accept` takes, telling `onMiss` of a QR code it
// will not take. The next read waits for the last, so a slow phone never stacks them up
export function startScanLoop({ video, reader, timer, handlers }) {
  const { accept, onFound, onMiss } = handlers;
  let timeout = null;
  let stopped = false;

  const readFrame = async () => {
    const text = hasFrame(video) ? await reader.read(video).catch(() => null) : null;
    const value = text === null ? null : accept(text);

    if (stopped) {
      return;
    }

    if (value) {
      stopped = true;
      onFound(value);
      return;
    }

    if (text !== null) {
      onMiss(text);
    }

    timeout = timer.setTimeout(readFrame, READ_EVERY_MS);
  };

  timeout = timer.setTimeout(readFrame, 0);

  return function stop() {
    stopped = true;
    timer.clearTimeout(timeout);
  };
}
