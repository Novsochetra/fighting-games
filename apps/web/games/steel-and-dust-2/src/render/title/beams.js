const BREATH_RATE = 0.009;
const SWAY_RATE = 0.004;
const SWAY = 2;
// a beam fades in steps as it falls, the pixel-art way
const FADE_ROWS = 10;
const FADE_STEP = 0.8;

export function beamLight(index, tick) {
  return 0.5 + 0.5 * Math.sin(tick * BREATH_RATE + index * 2.4);
}

function drawBeam(painter, { beam, slope, strength, lean }) {
  for (let fall = 0; fall < beam.length; fall++) {
    if (fall % FADE_ROWS === 0) {
      painter.alpha(strength * FADE_STEP ** (fall / FADE_ROWS));
    }

    painter.rect(Math.round(beam.x + lean - fall * slope), beam.y + fall, beam.width, 1);
  }
}

export function drawBeams(painter, { effect, tick, colors }) {
  const lean = Math.round(Math.sin(tick * SWAY_RATE) * SWAY);
  painter.use(colors.beam);
  painter.context.globalCompositeOperation = 'lighter';
  effect.beams.forEach((beam, index) => {
    const strength = effect.alpha * (0.25 + 0.75 * beamLight(index, tick));
    drawBeam(painter, { beam, slope: effect.slope, strength, lean });
  });

  painter.context.globalCompositeOperation = 'source-over';
  painter.alpha(1);
}
