import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { drawFxLoop } from './fx-sheets.js';
import { drawSandCrest } from './sand-crest.js';
import { drawSprayCrest } from './sea-spout.js';

function drawShockPeak(painter, { x, y, height }) {
  for (let row = 0; row <= height; row++) {
    const half = Math.round(((height - row) / height) * 3);
    painter.use(COLORS.outline).rect(x - half - 1, y - row, half * 2 + 3, 1);
  }

  for (let row = 0; row < height; row++) {
    const half = Math.round(((height - row) / height) * 3) - 1;
    if (half >= 0) {
      painter.use(FX_COLORS.shockLight).rect(x - half, y - row, half + 1, 1);
      painter.use(FX_COLORS.shockDark).rect(x + 1, y - row, half, 1);
    }
  }
}

function drawShockRidge(painter, wave) {
  const size = Math.max(4, 14 - wave.time * 0.4);
  for (let peak = 0; peak < 3; peak++) {
    const height = Math.round(size - peak * 3.5);
    if (height >= 3) {
      const x = Math.round(wave.x - wave.direction * peak * 6);
      drawShockPeak(painter, { x, y: wave.y, height });
    }
  }
}

function drawShockSprite(painter, { sprite, time, x, y, direction }, sheets) {
  drawFxLoop(painter, sheets, { name: sprite, time, x, y, facing: direction });
}

// a wave in the way of whoever sends it (`fxStyle` of a boss)
const CRESTS = {
  sea: drawSprayCrest,
  flood: drawSprayCrest,
  pool: drawSprayCrest,
  sand: drawSandCrest,
};

export function drawShockwaves(painter, shockwaves, fxSheets) {
  for (const wave of shockwaves) {
    const drawWave = wave.sprite ? drawShockSprite : (CRESTS[wave.style] ?? drawShockRidge);
    drawWave(painter, wave, fxSheets);
  }
}
