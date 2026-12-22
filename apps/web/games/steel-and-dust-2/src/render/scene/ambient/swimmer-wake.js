const DASH_GAP = 6;
const DASH_TICKS = 5;
const STRENGTH = 0.75;
// among a flood's own streaks a wake has to be the brighter
const FRONT_STRENGTH = 1;

// the pale line where a body meets the surface: without it one looks laid on the water
const waterline = ({ half, row, screenX }) => ({
  x: screenX - half + 1,
  y: row,
  width: half * 2 - 2,
  strength: 0.35,
});

// the dashes a swimmer leaves on the water behind it, shorter and fainter the older they are: on
// the surface seen edge on, or falling away toward the viewer where a flood is seen from its front
// (`spreads`), under the foam that hides its line
export function wakeDashes(wake) {
  const { half, reach, row, screenX, at, tick, spreads } = wake;
  const dashes = spreads ? [] : [waterline(wake)];
  if (!at.moves) {
    return dashes;
  }

  const slip = Math.floor(tick / DASH_TICKS) % DASH_GAP;
  for (let away = slip; away < reach; away += DASH_GAP) {
    const left = 1 - away / reach;
    const width = Math.max(2, Math.round(6 * left));
    const near = screenX - at.direction * (half + away);
    const down = spreads ? 2 + Math.round(away / 5) : Number(away > reach / 2);

    dashes.push({
      x: at.direction > 0 ? near - width : near,
      y: row + down,
      width,
      strength: (spreads ? FRONT_STRENGTH : STRENGTH) * left,
    });
  }

  return dashes;
}

export function drawSwimmerWake(painter, wake, color) {
  painter.use(color);
  for (const { x, y, width, strength } of wakeDashes(wake)) {
    painter.alpha(strength * wake.at.shown).rect(x, y, width, 1);
  }
}
