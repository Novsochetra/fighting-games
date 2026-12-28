// the sun's disc and the moon before it, both round the sun's own middle. The moon is a little the
// larger, comes in from the right and a little from above, and goes on to the left
const MOON = 1.07;
const COMES_FROM = { x: 0.96, y: -0.28 };
// a disc of whole pixels is roundest a little over its radius
const ROUND = 0.35;
const APART = ROUND * 2 + 0.1;

// so little of it left, in pixels, is a thread
const THREAD = 3.4;

export const TONE = { heart: 0, body: 1, limb: 2, edge: 3, moon: 4 };

function moonAt(phase, radius) {
  const away = (1 - phase) * (radius * (1 + MOON) + APART);

  return { x: COMES_FROM.x * away, y: COMES_FROM.y * away, radius: radius * MOON };
}

const inDisc = (x, y, { x: middleX = 0, y: middleY = 0, radius }) =>
  Math.hypot(x - middleX, y - middleY) <= radius + ROUND;

// the light is hottest where the moon is farthest from it, and a thread of it is hot all through
function lightTone(x, y, { radius, away, left }) {
  const depth = radius - Math.hypot(x, y);
  if (left < THREAD) {
    return depth < 0 ? TONE.limb : TONE.heart;
  }

  if (depth < Math.min(0.8, left * 0.16)) {
    return TONE.edge;
  }

  if (depth < Math.min(2.6, left * 0.34)) {
    return TONE.limb;
  }

  const lean = radius * 0.22 * (1 - left / (radius * 2));
  const heart = Math.hypot(x + away.x * lean, y + away.y * lean);

  return heart < radius * 0.56 ? TONE.heart : TONE.body;
}

export function sunTone(x, y, { radius, phase }) {
  if (!inDisc(x, y, { radius })) {
    return null;
  }

  const moon = moonAt(phase, radius);
  if (inDisc(x, y, moon)) {
    return TONE.moon;
  }

  const side = phase > 1 ? -1 : 1;
  const away = { x: COMES_FROM.x * side, y: COMES_FROM.y * side };
  const left = Math.abs(1 - phase) * radius * 2;

  return lightTone(x, y, { radius, away, left });
}

// the spots of light on a floor are pictures of the sun thrown through the leaves, so they are turned
// half round: what is eaten from the right is eaten from the left there
export function fleckTone(x, y, { radius, phase }) {
  const tone = sunTone(-x, -y, { radius, phase });

  return tone === null || tone === TONE.moon ? null : 0;
}

export function beadAt(phase, radius) {
  const side = phase > 1 ? 1 : -1;

  return {
    x: Math.round(COMES_FROM.x * radius * side),
    y: Math.round(COMES_FROM.y * radius * side),
  };
}
