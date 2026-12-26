import { FX_COLORS } from '../../../art/fx-colors.js';

// the few ripples that lap along a hull seen under clear water: how long each is, how long it takes to
// come and go, how far it slips astern in that while, and where along the hull it comes up, by turns
const LAPS = [
  { long: 24, ticks: 170, slips: 22, along: [0.3, 0.62, 0.44] },
  { long: 17, ticks: 130, slips: 16, along: [0.78, 0.2, 0.7] },
  { long: 20, ticks: 210, slips: 26, along: [0.52, 0.86, 0.12] },
];
// the share of it, from its middle out, that is drawn in each tone
const TONES = [
  { to: 0.4, color: FX_COLORS.jadeFoam, alpha: 0.62 },
  { to: 0.72, color: FX_COLORS.jadeLap, alpha: 0.62 },
  { to: 1, color: FX_COLORS.jadeLap, alpha: 0.3 },
];

export function lapAt({ long, ticks, slips, along }, { tick, i, width }) {
  const clock = tick + i * 61;
  const share = (clock % ticks) / ticks;
  const turn = Math.floor(clock / ticks) % along.length;

  return {
    x: Math.round(width * along[turn] - slips * share),
    half: Math.round((long / 2) * Math.sin(Math.PI * share)),
    strength: Math.sin(Math.PI * share),
  };
}

export function drawHullLaps(painter, { place, width, tick, waterline }) {
  LAPS.forEach((lap, i) => {
    const { x, half, strength } = lapAt(lap, { tick, i, width });
    for (let out = -half; out <= half; out++) {
      const share = Math.abs(out) / Math.max(1, half);
      const { color, alpha } = TONES.find(({ to }) => share <= to);
      const row = waterline - 2 + (i % 2) + (share > 0.55 ? 1 : 0);
      painter.use(color).alpha(alpha * strength);
      painter.rect(place.x + x + out, row, 1, 1);
    }
  });

  painter.alpha(1);
}
