// what a scan shows over the game: the camera, a frame to aim with, a line of help and a way out.
// It is in the game's own words and painted by its styles through these class names
function element(document, tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  if (text !== undefined) {
    node.textContent = text;
  }

  return node;
}

// iPhone plays a camera only inline and muted, else it waits for a tap or goes full screen
function cameraVideo(document) {
  const video = element(document, 'video', 'qr-scan-video');
  video.muted = true;
  video.setAttribute('playsinline', '');
  video.setAttribute('muted', '');
  video.setAttribute('aria-hidden', 'true');

  return video;
}

export function createScanView(document, { words, onCancel }) {
  const root = element(document, 'div', 'qr-scan');
  root.setAttribute('role', 'dialog');
  root.setAttribute('aria-label', words.title);

  const video = cameraVideo(document);

  const frame = element(document, 'div', 'qr-scan-frame');
  frame.setAttribute('aria-hidden', 'true');

  const hint = element(document, 'p', 'qr-scan-hint', words.hint);
  hint.setAttribute('aria-live', 'polite');

  const cancel = element(document, 'button', 'qr-scan-cancel', words.cancel);
  cancel.type = 'button';
  cancel.addEventListener('click', onCancel);

  root.append(video, frame, hint, cancel);

  return {
    root,
    video,
    cancel,
    say: (text) => (hint.textContent = text),
  };
}
