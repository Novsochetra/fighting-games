import { clamp } from '../lib/scalar.js';

const DASH = { desk: 116, phone: 78 };

// On a phone the dash is lower and keeps to the middle, between the player's thumbs, or over them
// where the phone is held upright.
export function layoutFor({ width, height }, { isPhone, thumbs = 0 }) {
  const middle = Math.round(width / 2);
  const deep = isPhone ? DASH.phone : DASH.desk;
  const top = height - deep - thumbs;
  const size = isPhone ? 52 : 78;
  const gap = isPhone ? 8 : 14;
  const y = top + (isPhone ? 17 : 24);
  const screenAt = (place) => ({
    x: Math.round(middle + place * (size + gap) - size / 2),
    y,
    width: size,
    height: size,
  });

  return {
    middle,
    top,
    isPhone,
    half: clamp(Math.round(width * 0.5), 0, isPhone ? 150 : 330),
    left: screenAt(-1),
    center: screenAt(0),
    right: screenAt(1),
    glass: { half: isPhone ? 72 : 104, top: isPhone ? 26 : 34, bottom: top - 6 },
  };
}
