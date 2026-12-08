// a cone of daylight falls through a hole in the ceiling, slanting as the sun does, brightest at the
// top, a soft pool on the floor; drawn a band of rows at a time, added onto what is under it
export const BAND = 4;
const SLANT = 12;
const EDGE = 0.45;
const MOTES = 14;
const BREATH = 0.25;

export function coneSpan(cone, y) {
  const share = Math.min(1, Math.max(0, (y - cone.top) / Math.max(1, cone.floor - cone.top)));
  const centre = cone.x + (cone.slant ?? SLANT) * share;
  const width = cone.topWidth + (cone.floorWidth - cone.topWidth) * share;

  return { left: Math.round(centre - width / 2), right: Math.round(centre + width / 2), share };
}

// its edges fade out in steps, the outer one a checker of every other band, so it has no hard rim
function drawBands(painter, { cone, pulse }) {
  const [high, low] = cone.alpha ?? [0.16, 0.06];

  for (let y = cone.top; y < cone.floor; y += BAND) {
    const { left, right, share } = coneSpan(cone, y + BAND / 2);
    const strength = (high + (low - high) * share) * pulse;
    const outer = ((y - cone.top) / BAND) % 2 ? 3 : 0;

    painter.alpha(strength * EDGE * 0.5).rect(left - 2 - outer, y, outer, BAND);
    painter.rect(right + 2, y, outer, BAND);
    painter.alpha(strength * EDGE).rect(left - 2, y, 2, BAND);
    painter.rect(right, y, 2, BAND);
    painter.alpha(strength).rect(left, y, right - left, BAND);
  }
}

// the pool of light on the floor, wider than the cone's foot and softer at its ends
function drawPool(painter, cone) {
  const { left, right } = coneSpan(cone, cone.floor);
  const [, low] = cone.alpha ?? [0.16, 0.06];
  const pool = cone.pool ?? low * 1.6;

  painter.alpha(pool).rect(left, cone.floor - 2, right - left, 3);
  painter.alpha(pool * 0.6).rect(left - 6, cone.floor - 1, right - left + 12, 2);
}

function drawMotes(painter, cone, tick) {
  painter.use(cone.moteColor);
  for (let i = 0; i < MOTES; i++) {
    const height = cone.floor - cone.top;
    const y = cone.top + ((i * 37 + tick * (0.2 + (i % 3) * 0.07)) % height);
    const { left, right } = coneSpan(cone, y);
    const x =
      left + ((i * 53 + Math.round(Math.sin(tick / 40 + i) * 4)) % Math.max(1, right - left));
    const size = i % 3 ? 1 : 2;
    const glow = 0.3 + 0.4 * Math.abs(Math.sin(tick * 0.04 + i));
    painter.alpha(glow).rect(x, Math.round(y), size, size);
  }
}

export function drawCone(painter, { cone, color, moteColor, tick }) {
  const pulse = 1 + BREATH * Math.sin((tick / 180) * Math.PI * 2 + cone.x * 0.05);

  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';
  painter.use(color);

  drawBands(painter, { cone, pulse });
  drawPool(painter, cone);
  if (moteColor) {
    drawMotes(painter, { ...cone, moteColor }, tick);
  }

  context.restore();
  painter.alpha(1);
}
