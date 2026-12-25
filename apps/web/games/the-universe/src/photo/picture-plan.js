export const SHAPES = { screen: null, wide: 16 / 9, square: 1, tall: 9 / 16 };
export const SIZES = { hd: 1920 * 1080, '4k': 3840 * 2160, '8k': 7680 * 4320 };

const MOST_SAMPLES = 34e6;
const MOST_SAMPLES_ON_A_PHONE = 8.5e6;

export function frameIn(screen, shape) {
  const ratio = SHAPES[shape] ?? screen.w / screen.h;

  return ratio < screen.w / screen.h
    ? { w: screen.h * ratio, h: screen.h }
    : { w: screen.w, h: screen.w / ratio };
}

// each point of the picture is drawn a few times to smooth its edges, and a phone's tab dies when
// all of that needs more memory than it may have
function smoothingFor(points, isPhone) {
  const times = (isPhone ? MOST_SAMPLES_ON_A_PHONE : MOST_SAMPLES) / points;

  if (times >= 4) {
    return 4;
  }

  return times >= 2 ? 2 : 0;
}

export function planPicture({ screen, shape, size, longestSide, isPhone }) {
  const frame = frameIn(screen, shape);
  const ratio = frame.w / frame.h;
  const wanted = { width: Math.sqrt(SIZES[size] * ratio), height: Math.sqrt(SIZES[size] / ratio) };
  const fit = Math.min(1, longestSide / Math.max(wanted.width, wanted.height));
  const width = Math.round(wanted.width * fit);
  const height = Math.round(wanted.height * fit);

  return {
    width,
    height,
    crop: screen.h / frame.h,
    smoothing: smoothingFor(width * height, isPhone),
  };
}
