import { VIEW_WIDTH } from '../../../config.js';
import { inLight } from '../../fx/fine-pixels.js';
import { drawStamped } from '../../stamps.js';
import { TAU } from './motion.js';

// from the widest step in: [share of the light's reach, how strong, which of its two inks], each so
// weak that no edge shows
const STEPS = [
  [1, 0.07, 0],
  [0.8, 0.08, 0],
  [0.62, 0.1, 0],
  [0.45, 0.12, 1],
  [0.28, 0.15, 1],
  [0.14, 0.18, 1],
];
const BREATH = 0.3;

function layStep(context, { x, y, rx, ry }) {
  for (let dy = -ry; dy <= ry; dy++) {
    const half = Math.round(rx * Math.sqrt(1 - (dy / (ry + 0.5)) ** 2));
    context.fillRect(x - half, y + dy, half * 2 + 1, 1);
  }
}

const strengthAt = ({ alpha = 1, pulse, phase = 0 }, tick) =>
  alpha * (1 - BREATH + BREATH * Math.sin(((tick + phase) / pulse) * TAU));

function drawLight(painter, { light, inks }, { tick, cameraX, power, shares }) {
  const { rx, ry, ink } = light;
  const x = Math.round(light.x - cameraX);
  const left = x - rx;
  const width = rx * 2 + 1;
  if (left >= VIEW_WIDTH || left + width <= 0) {
    return;
  }

  painter.alpha(strengthAt(light, tick) * power * (shares?.onSpot(x) ?? 1));
  drawStamped(painter, {
    ...{
      key: `soft-light|${ink}|${rx}|${ry}`,
      x: left,
      y: light.y - ry,
      width,
      height: ry * 2 + 1,
    },

    draw: (context, atX, atY) => {
      for (const [share, strength, tone] of STEPS) {
        context.globalAlpha = strength;
        context.fillStyle = inks[tone];
        const reach = { rx: Math.round(rx * share), ry: Math.round(ry * share) };
        layStep(context, { x: atX + rx, y: atY + ry, ...reach });
      }
    },
  });
}

// the light round something painted that shines (a lamp, a line in a hull), added onto what is there
// and breathing slowly: `lights` are { x, y, rx, ry, ink, pulse }, x from the zone's left wall, `ink` one
// of the road's own (`softLights`: [the far light, the near light]). They may all hang on something in
// the fight (`power`, a share of it)
export function drawSoftLights(painter, { effect, tick, cameraX, colors, game, shares }) {
  const power = effect.power?.(game) ?? 1;
  if (power <= 0) {
    return;
  }

  inLight(painter.context, () => {
    for (const light of effect.lights) {
      const inks = colors.softLights[light.ink];
      drawLight(painter, { light, inks }, { tick, cameraX, power, shares });
    }
  });
  painter.alpha(1);
}
