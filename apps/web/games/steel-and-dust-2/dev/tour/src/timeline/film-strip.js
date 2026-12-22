import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';

// the strip under the timeline is drawn from what the game itself shows as the tour plays: a
// narrow slice from the middle of each frame, clear of the HUD, laid down where the camera stands
export const STRIP_HEIGHT = 64;
const HUD_ROWS = 40;
const SLICE_FROM = 150;
const SLICE_WIDTH = 84;
const SCALE = STRIP_HEIGHT / (VIEW_HEIGHT - HUD_ROWS);

export function stripWidth(mission) {
  return Math.ceil(mission.length * SCALE);
}

export function stripFor(strips, doc, missionIndex, mission) {
  if (!strips.has(missionIndex)) {
    const canvas = doc.createElement('canvas');
    Object.assign(canvas, { width: stripWidth(mission), height: STRIP_HEIGHT });
    canvas.className = 'timeline-strip';
    strips.set(missionIndex, canvas);
  }

  return strips.get(missionIndex);
}

// where the camera stops at a road's end, that end of the frame is laid down too, as no frame
// further on shows it
export function sliceOf(cameraX, { roadFrom, length }) {
  const from = cameraX <= roadFrom + 1 ? 0 : SLICE_FROM;
  const to = cameraX >= length - VIEW_WIDTH - 1 ? VIEW_WIDTH : SLICE_FROM + SLICE_WIDTH;

  return { from, width: to - from };
}

// a ride's stretch is cut into pictures side by side, each of the riders at that share of the way
export function rideSlice({ from, to }, share, ridersX) {
  const count = Math.max(1, Math.round((to - from) / SLICE_WIDTH));
  const width = (to - from) / count;
  const picture = Math.min(count - 1, Math.floor(share * count));
  const left = Math.min(Math.max(ridersX - width / 2, 0), VIEW_WIDTH - width);

  return { at: from + picture * width, from: left, width };
}

// `from` and `width` are the slice in the frame, `at` where on the road it is laid
export function laySlice(strip, frame, { at, from, width }) {
  const factor = frame.width / VIEW_WIDTH;
  const context = strip.getContext('2d');
  context.imageSmoothingQuality = 'high';

  context.drawImage(
    frame,
    from * factor,
    HUD_ROWS * factor,
    width * factor,
    (VIEW_HEIGHT - HUD_ROWS) * factor,
    Math.round(at * SCALE),
    0,
    Math.ceil(width * SCALE),
    STRIP_HEIGHT,
  );
}
