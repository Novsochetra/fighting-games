import { drawFx } from './fx-sprite.js';
import { drawLampHalos } from './fog-tide-lights.js';
import { drawPartingWisps } from './fog-tide-partings.js';

const TONGUE_REACH = 210;
const FOG = { blend: 'source-over' };

// false while the pictures load, so the caller draws the tide in rows instead
export function drawTideBank(painter, tide) {
  const { sprites, front, tick, alpha } = tide;
  const sway = Math.round(Math.sin(tick / 70) * 4);
  const back = { ...FOG, x: front - TONGUE_REACH + 28 + sway, y: 0, alpha };
  if (!drawFx(painter, sprites, 'tide-bank-back', back)) {
    return false;
  }

  drawFx(painter, sprites, 'tide-bank', { ...FOG, x: front - TONGUE_REACH - sway, y: 0, alpha });
  drawPartingWisps(painter, tide);
  drawLampHalos(painter, tide);

  return true;
}
