// the pearl crown round the black sun: a close ring of light, two long streamers on one slant and short
// brushes between them. Each ray is [its angle in degrees, 0 to the right and on clockwise; how far
// past the disc it reaches, in the disc's radii; how wide it is at its foot, in degrees]
const RAYS = [
  [211, 2.9, 78],
  [31, 3.1, 74],
  [188, 1.9, 60],
  [238, 1.5, 58],
  [8, 1.5, 56],
  [57, 1.9, 62],
  [280, 1.2, 70],
  [322, 1.1, 60],
  [100, 1.35, 70],
  [146, 1.15, 60],
];
const RING = 0.55;
// a ray is dimmer than the ring it grows from
const DIM = 0.74;
// how strong the light is where each tone begins, the brightest first
const STEPS = [0.6, 0.36, 0.18, 0.07];
export const CORONA_FRAMES = 8;
const BREATH = 0.1;

const turnBetween = (first, second) => Math.abs(((first - second + 540) % 360) - 180);

// the rays grow and shrink a little, each at a time of its own, and come round to where they began
const lengthOf = (reach, index, { frame, flare }) =>
  reach * flare * (1 + BREATH * Math.sin(((frame + index * 3) / CORONA_FRAMES) * Math.PI * 2));

function rayLight(angle, past, { ray, length }) {
  const share = 1 - past / length;
  const aside = turnBetween(angle, ray[0]);
  if (share <= 0 || aside >= ray[2] / 2) {
    return 0;
  }

  const half = (ray[2] / 2) * Math.max(0.1, share ** 1.6);

  return DIM * share * Math.max(0, 1 - aside / half);
}

// the crown's tone at `x`, `y` from its middle, 0 the brightest, or null outside its light. A picture of
// it asks this of tens of thousands of pixels, so what they share is worked out once
export function crownTones({ radius, frame = 0, flare = 1 }) {
  const lengths = RAYS.map((ray, i) => lengthOf(ray[1], i, { frame, flare }));
  const farthest = Math.max(...lengths);

  return (x, y) => {
    const past = Math.hypot(x, y) / radius - 1;
    if (past < 0 || past > farthest) {
      return null;
    }

    const angle = ((Math.atan2(y, x) * 180) / Math.PI + 360) % 360;
    let light = 1 - past / (RING * flare);
    for (let i = 0; i < RAYS.length; i++) {
      light = Math.max(light, rayLight(angle, past, { ray: RAYS[i], length: lengths[i] }));
    }

    const tone = STEPS.findIndex((step) => light >= step);

    return tone < 0 ? null : tone;
  };
}

export const coronaReach = (radius, flare = 1) =>
  Math.ceil(radius * (1 + Math.max(...RAYS.map((ray) => ray[1])) * flare * (1 + BREATH)));
