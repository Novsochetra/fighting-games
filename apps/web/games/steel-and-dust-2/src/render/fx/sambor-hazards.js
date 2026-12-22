import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { clamp } from '../../lib/math.js';
import { PIXEL, snap } from './fine-pixels.js';

// three rims of sound one behind the other, each lower, thinner and dimmer than the one ahead
const RIMS = [
  { back: 0, tall: 20, deep: 8, thick: 2.5, color: COLORS.cream, glow: FX_COLORS.amberGold },
  {
    back: 9,
    tall: 15,
    deep: 6,
    thick: 1.5,
    color: FX_COLORS.amberGold,
    glow: FX_COLORS.amberEmber,
  },
  {
    back: 16,
    tall: 10,
    deep: 4,
    thick: 1,
    color: FX_COLORS.amberEmber,
    glow: FX_COLORS.amberEmber,
  },
];
// drawn from the last rim forward, so the one ahead lies over those behind it
const BACK_FIRST = [...RIMS].reverse();
// where up its height a rim bulges furthest, and how far it curls back over at the top
const BULGE_AT = 0.3;
const CURL = 0.72;
const GLOW_WIDTH = 4;
const TRAIL = 26;
const FADES_FROM = 92;
const FADE_TICKS = 18;

const bulge = (share, deep) => deep * Math.sqrt(Math.max(0, 1 - ((share - BULGE_AT) / CURL) ** 2));

// from the front edge back: a dark line so it reads on pale stone, the rim, and its glow behind it
function layersOf({ thick, color, glow }) {
  return [
    { from: -PIXEL, width: PIXEL, color: FX_COLORS.rootCrack, alpha: 0.7 },
    { from: 0, width: thick, color, alpha: 1 },
    { from: thick, width: GLOW_WIDTH, color: glow, alpha: 0.4 },
  ];
}

function drawRim(context, wave, { rim, fade }) {
  const { back, tall, deep } = rim;
  const { direction } = wave;
  const height = tall + ((wave.time >> 2) % 2);

  for (const { from, width, color, alpha } of layersOf(rim)) {
    context.globalAlpha = alpha * fade;
    context.fillStyle = color;
    for (let up = 0; up < height; up += PIXEL) {
      const front = snap(wave.x + direction * (bulge(up / height, deep) - back - from));
      context.fillRect(
        direction > 0 ? front - width : front,
        snap(wave.y - up) - PIXEL,
        width,
        PIXEL,
      );
    }
  }
}

export function drawRoarWave(painter, wave) {
  const { context } = painter;
  const fade = clamp(1 - (wave.time - FADES_FROM) / FADE_TICKS, 0.15, 1);
  const from = wave.direction > 0 ? wave.x - TRAIL : wave.x;

  context.save();
  context.globalAlpha = 0.6 * fade;
  context.fillStyle = FX_COLORS.amberGold;
  context.fillRect(snap(from), snap(wave.y), TRAIL, 1);
  for (const rim of BACK_FIRST) {
    drawRim(context, wave, { rim, fade });
  }

  context.restore();
}

// it gathers and darkens as the lion overhead makes ready, and is not yet the spot it lands on
export function drawPerchShadow(painter, shadow) {
  const grown = clamp(shadow.time / 60, 0, 1);
  const half = Math.round(7 + 7 * grown);

  painter.alpha(0.28 + 0.22 * grown).use(COLORS.outline);
  painter.rect(shadow.x - half, shadow.y - 1, half * 2, 3);
  painter.rect(shadow.x - half + 3, shadow.y - 2, half * 2 - 6, 5);
  painter.alpha(1);
}
