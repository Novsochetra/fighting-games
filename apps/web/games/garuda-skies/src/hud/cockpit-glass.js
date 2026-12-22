import { DEGREE } from '../lib/scalar.js';
import { add, scale } from '../lib/vectors.js';
import { pathOf, spotOf } from '../sim/jet.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { heightWords, speedWords } from './instruments.js';

function dashInside(pixels, [from, upto], { isInside, color, isDashed }) {
  const steps = Math.ceil(Math.hypot(upto[0] - from[0], upto[1] - from[1]));
  for (let i = 0; i <= steps; i++) {
    const share = i / Math.max(1, steps);
    const x = Math.round(from[0] + (upto[0] - from[0]) * share);
    const y = Math.round(from[1] + (upto[1] - from[1]) * share);
    const isGap = Math.abs(share - 0.5) < 0.16 || (isDashed && i % 6 > 3);
    if (!isGap && isInside(x, y)) {
      pixels.dot(x, y, color);
    }
  }
}

function drawNose({ pixels, project, hud }, { you }, { isInside, color }) {
  const place = project(add(spotOf(you.jet), scale(pathOf(you.jet), 900)));
  if (!place || !isInside(...place)) {
    return;
  }

  const [x, y] = place.map(Math.round);
  const tone = hud.time - hud.hitAt < 0.12 ? PAINT.gold : color;
  pixels.ring(x, y, 4, tone);
  pixels.run(x - 11, y, 7, tone);
  pixels.run(x + 5, y, 7, tone);
  pixels.box([x, y - 9, 1, 5], tone);
}

export function drawGlassNumbers(scene, { glass, middle }, { flight, colors }) {
  const { pixels, projectWay } = scene;
  const { you } = flight;
  const { half, top, bottom } = glass;
  const isInside = (x, row) => Math.abs(x - middle) < half - 4 && row > top + 4 && row < bottom - 8;

  for (const step of [-30, -20, -10, 0, 10, 20, 30]) {
    const height = Math.tan(step * DEGREE) * 4000;
    const wide = step === 0 ? 620 : 260;
    const ends = [-1, 1].map((side) => {
      const angle = you.jet.heading + (side * wide) / 4000;

      return projectWay([Math.sin(angle) * 4000, height, Math.cos(angle) * 4000]);
    });
    if (ends[0] && ends[1]) {
      dashInside(pixels, ends, { isInside, color: colors.glow, isDashed: step < 0 });
    }
  }

  drawNose(scene, flight, { isInside, color: colors.glow });

  const y = Math.round((top + bottom) / 2);
  const number = { y, color: colors.glow, edge: PAINT.ink };
  write(pixels, speedWords(you.jet), { ...number, x: middle - half + 5 });
  write(pixels, heightWords(you.jet), { ...number, x: middle + half - 5, align: 'right' });
}
