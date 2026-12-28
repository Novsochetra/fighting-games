import { VIEW_WIDTH } from '../../../../src/config.js';

// the game's canvas inside its frame, in the overlay's own pixels: the overlay lies over the whole
// frame, and the game fits its canvas into the frame as it fits a window
export function gameBox(overlay, frame, canvas) {
  const over = overlay.getBoundingClientRect();
  const outer = frame.getBoundingClientRect();
  const inner = canvas.getBoundingClientRect();

  return {
    left: outer.left - over.left + inner.left,
    top: outer.top - over.top + inner.top,
    width: inner.width,
    height: inner.height,
    scale: inner.width / VIEW_WIDTH,
  };
}

export function toWorld(box, cameraX, { x, y }) {
  return { x: cameraX + (x - box.left) / box.scale, y: (y - box.top) / box.scale };
}

export function toOverlay(box, cameraX, { left, top, width = 0, height = 0 }) {
  return {
    left: box.left + (left - cameraX) * box.scale,
    top: box.top + top * box.scale,
    width: width * box.scale,
    height: height * box.scale,
  };
}

export function inView(cameraX, { left, width }) {
  return left + width > cameraX && left < cameraX + VIEW_WIDTH;
}

export function pointIn(overlay, event) {
  const box = overlay.getBoundingClientRect();

  return { x: event.clientX - box.left, y: event.clientY - box.top };
}

// the overlay's canvas has the screen's own pixels, so its lines are sharp
export function sizeOverlay(overlay) {
  const scale = overlay.ownerDocument.defaultView.devicePixelRatio || 1;
  const width = Math.round(overlay.clientWidth * scale);
  const height = Math.round(overlay.clientHeight * scale);
  if (overlay.width !== width || overlay.height !== height) {
    Object.assign(overlay, { width, height });
  }

  return scale;
}
