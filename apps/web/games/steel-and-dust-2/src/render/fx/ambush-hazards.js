import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawHangingMark } from '../fighters/roof-rope.js';
import { drawDropShadow } from './drop-shadow.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawPerchedRaider } from './perched-raider.js';

const MOUND_SCALE = 0.75;
// a road's own mound (`look`) is drawn a pixel to a world pixel
const OWN_SCALE = 2;

// a raider waiting overhead shows as its shadow on the road under it, and itself too while it
// waits on a ledge in sight; one waiting its turn on a perch is not up there yet
export function drawDropMark(painter, mark, sheets, road) {
  if (mark.delay > 0) {
    return;
  }

  drawDropShadow(painter, mark, road.floorAt);
  if (!mark.raider && Number.isFinite(mark.roofY)) {
    drawHangingMark(painter, mark, road);
  }

  if (mark.perch?.kind === 'ledge' && !mark.raider) {
    drawPerchedRaider(painter, mark, road);
  }
}

// a mound loops its strip as it crawls, and quicker, shaking, as it stops to rumble
export function drawMound(painter, mound, sheets) {
  if (mound.eruptAt) {
    return;
  }

  const name = mound.look ?? 'mound';
  const { frames, ticks } = FX_SPRITES[name];
  const rumbling = mound.haltAt > 0;
  const frame = Math.floor(mound.time / (rumbling ? 3 : ticks)) % frames;
  const shakeX = rumbling ? ((mound.time >> 1) & 1) * 2 - 1 : 0;

  drawFxFrame(painter, sheets, {
    name,
    frame,
    x: mound.x + shakeX,
    y: mound.y,
    scale: mound.look ? OWN_SCALE : MOUND_SCALE,
    facing: mound.direction,
  });
}
