import { TAU, isOnScreen, trait, wrapX } from './motion.js';

const SALT = 31000;
// a mote is at its full light this far inside the beam's sides, and this far from where it begins and ends
const SIDE = 0.24;
const END = 0.16;
const FULL = 0.62;
const LEAST = 0.22;

const within = (share, reach) => Math.min(1, Math.min(share, 1 - share) / reach);

// one grain of dust sinking through a beam that leans (`slope`, px a row): where it is, and how much of the light it
// catches there, nothing at the beam's own edges
export function beamMoteAt(beam, { i, tick, cameraX, slope }) {
  const seed = SALT + Math.round(beam.x) * 17 + i;
  const span = beam.bottom - beam.top;
  const depth = wrapX(trait(seed, 0) * span + tick * (0.05 + trait(seed, 1) * 0.07), span);
  const sway = Math.sin(tick * (0.006 + trait(seed, 2) * 0.008) + trait(seed, 3) * TAU) * 0.12;
  const across = trait(seed, 4) + sway;
  const y = beam.top + depth;
  const turning =
    0.6 + 0.4 * Math.sin(tick * (0.03 + trait(seed, 5) * 0.05) + trait(seed, 6) * TAU);

  return {
    x: Math.round(beam.x + y * slope + across * beam.width - cameraX),
    y: Math.round(y),
    light: Math.max(0, within(across, SIDE)) * within(depth / span, END) * turning,
  };
}

export function drawBeamMotes(painter, { effect, tick, cameraX, colors }) {
  const [bright, dim] = colors.beamMote;
  for (const beam of effect.beams) {
    for (let i = 0; i < beam.count; i++) {
      const mote = beamMoteAt(beam, { i, tick, cameraX, slope: effect.slope });
      if (mote.light > LEAST && isOnScreen(mote.x, mote.y, 1)) {
        painter.use(mote.light > FULL ? bright : dim).rect(mote.x, mote.y, 1, 1);
      }
    }
  }
}
