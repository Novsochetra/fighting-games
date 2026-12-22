const FALL_TICKS = 34;
const RING_TICKS = 54;
const RING_BEATS = 5;
const DROP_LENGTH = 2;
const REST_STEP = 97;

export function dripAt({ every }, index, tick) {
  const clock = (tick + index * REST_STEP) % every;
  if (clock < FALL_TICKS) {
    return { fall: (clock / FALL_TICKS) ** 2 };
  }

  const opened = (clock - FALL_TICKS) / RING_TICKS;

  return opened < 1 ? { beat: Math.floor(opened * RING_BEATS) } : null;
}

function drawRing(painter, { x, y }, beat) {
  const half = 1 + beat * 2;
  const strength = 0.7 * (1 - beat / RING_BEATS);
  painter
    .alpha(strength)
    .rect(x - half, y, 1, 1)
    .rect(x + half, y, 1, 1)
    .rect(x - half + 1, y + 1, half * 2 - 1, 1);
  painter.alpha(strength * 0.6).rect(x - half + 1, y - 1, half * 2 - 1, 1);
}

export function drawDrips(painter, { effect, tick, colors }) {
  painter.use(colors.drip);
  effect.drips.forEach((drip, index) => {
    const now = dripAt(effect, index, tick);
    if (now?.fall !== undefined) {
      const y = Math.round(drip.from + (drip.y - drip.from) * now.fall);
      painter.alpha(0.7).rect(drip.x, y - DROP_LENGTH, 1, DROP_LENGTH);
    } else if (now) {
      drawRing(painter, drip, now.beat);
    }
  });

  painter.alpha(1);
}
