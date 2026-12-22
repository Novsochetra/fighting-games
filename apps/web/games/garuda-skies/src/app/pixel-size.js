const WORLD_HEIGHT = 340;
const DESK = { width: 560, height: 350 };
const PHONE = { width: 480, height: 270 };
const UPRIGHT_PHONE = { width: 250, height: 440 };

export const isPhoneSized = ({ innerWidth, innerHeight }) =>
  Math.min(innerWidth, innerHeight) < 500;

export const worldPixelFor = ({ wide, tall }) =>
  Math.max(1, Math.round(Math.min(wide, tall) / WORLD_HEIGHT));

function leastFor({ wide, tall }, isPhone) {
  if (!isPhone) {
    return DESK;
  }

  return tall > wide ? UPRIGHT_PHONE : PHONE;
}

// The cards are drawn on dots of their own size: a phone needs bigger ones to be read and tapped.
export function cardPixelFor({ wide, tall }, isPhone) {
  const least = leastFor({ wide, tall }, isPhone);
  const exact = Math.min(wide / least.width, tall / least.height);
  const step = exact < 2 ? 0.5 : 1;

  return Math.max(isPhone ? 1 : 0.5, Math.floor(exact / step) * step);
}
