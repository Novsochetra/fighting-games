const PACE = 7;
const SETTLED = 0.001;
const STRAIGHT = { x: 0, y: 0 };
const UPRIGHT_PHONE = { x: 0, y: 0.2 };
const SIDEWAYS_PHONE = { x: 0.22, y: 0 };

// A sheet on a phone covers the middle of the screen, so the view leans until the middle shows beside it.
export function leanBeside({ isCovered, screen }) {
  if (!isCovered) {
    return STRAIGHT;
  }

  if (screen.w <= 640 && screen.h > screen.w) {
    return UPRIGHT_PHONE;
  }

  return screen.h <= 480 && screen.w <= 1180 ? SIDEWAYS_PHONE : STRAIGHT;
}

export function leanCloser(lean, want, dt) {
  const share = 1 - Math.exp(-dt * PACE);
  const x = lean.x + (want.x - lean.x) * share;
  const y = lean.y + (want.y - lean.y) * share;

  return Math.hypot(want.x - x, want.y - y) < SETTLED ? want : { x, y };
}

export function leanCamera(camera, { x, y }, { w: width, h: height }) {
  if (x || y) {
    camera.setViewOffset(width, height, x * width, y * height, width, height);
  } else if (camera.view?.enabled) {
    camera.clearViewOffset();
  }
}
