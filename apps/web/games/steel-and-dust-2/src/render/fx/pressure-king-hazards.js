import { HARPOON_AT } from '../../data/enemies/pressure-king-beats.js';
import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { burnt, hasBurst } from '../../sim/hazards/pressure-king-bombs.js';
import { harpoonRow } from '../../sim/hazards/pressure-king-harpoon.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawKingBurst } from './pressure-king-burst.js';
import { drawBombMark, drawJointMark } from './pressure-king-marks.js';
import { drawSteamColumn, drawWaveStrip } from './pressure-king-strips.js';
import { drawFlood } from './pressure-king-water.js';

const SHAFT = 33;
const STEEP = 5;
const HOT = 3;
const BLINKS = [12, 6, 3];
const FLAME_FOOT = 8;

function layCable(context, { image, frameHeight }, { at, x, y, width }) {
  context.drawImage(image, at, 0, width, frameHeight, x, y, width, frameHeight);
}

// the painted cable from his muzzle to the harpoon: on its way down in upright slices, and level in whole lengths. The
// harpoon is never turned, so the slices bend to where its end is
function drawCable({ context }, sheets, { from, row, direction, far, y: end }) {
  if (!sheets.ready.kingCable) {
    return;
  }

  const cable = { ...FX_SPRITES.kingCable, image: sheets.images.kingCable };
  const long = far - SHAFT;
  const shape = { from, row };
  const bends = end - harpoonRow(shape, long);
  const placeAt = (at, width) => Math.round(from.x) + (direction < 0 ? -at - width : at);
  let last = Math.round(from.y) - cable.anchorY;
  for (let at = 0; at < Math.min(long, HARPOON_AT.drops); at++) {
    const y = Math.round(harpoonRow(shape, at) + bends * (at / long) ** 2) - cable.anchorY;
    // where it is steeper than it is thick, a column of it takes more than one slice
    for (let top = Math.min(last + STEEP, y); top <= y; top += STEEP) {
      layCable(context, cable, { at: at % cable.frameWidth, x: placeAt(at, 1), y: top, width: 1 });
    }

    layCable(context, cable, { at: at % cable.frameWidth, x: placeAt(at, 1), y, width: 1 });
    last = y;
  }

  for (let at = HARPOON_AT.drops; at < long; at += cable.frameWidth) {
    const width = Math.round(Math.min(cable.frameWidth, long - at));
    layCable(context, cable, {
      at: 0,
      x: placeAt(at, width),
      y: Math.round(row) - cable.anchorY,
      width,
    });
  }
}

function drawHarpoon(painter, shot, sheets) {
  drawCable(painter, sheets, shot);
  const { x, y, direction } = shot;
  const at = { x: Math.round(x), y: Math.round(y), facing: -direction };
  drawFxFrame(painter, sheets, { ...at, name: 'kingHarpoon', frame: 0, scale: WORLD_SIZE });
}

const isHot = (bomb) => {
  const share = burnt(bomb);
  const every = BLINKS[Math.min(2, Math.floor(share * 3))];

  return Math.floor(bomb.time / every) % 2 === 1;
};

function drawBomb(painter, bomb, sheets) {
  if (hasBurst(bomb)) {
    drawKingBurst(painter, bomb, sheets);
    return;
  }

  const at = { x: Math.round(bomb.x), y: Math.round(bomb.y) };
  const frame = isHot(bomb) ? HOT : bomb.frame;
  drawFxFrame(painter, sheets, { ...at, name: 'kingBomb', frame, scale: WORLD_SIZE });
}

// sent back it burns all the way, and leaves flames where it has just been
function drawBombBack(painter, bomb, sheets) {
  const { frames } = FX_SPRITES.pkFlame;
  (bomb.trail ?? []).forEach(({ x, y }, i) => {
    drawFxFrame(painter, sheets, {
      ...{ name: 'pkFlame', frame: (bomb.time + i * 3) % frames, scale: WORLD_SIZE },
      ...{ x: Math.round(x), y: Math.round(y) + FLAME_FOOT },
    });
  });
  const at = { x: Math.round(bomb.x), y: Math.round(bomb.y) };
  drawFxFrame(painter, sheets, { ...at, name: 'kingBomb', frame: HOT, scale: WORLD_SIZE });
}

export const PRESSURE_KING_DRAWERS = {
  kingHarpoon: drawHarpoon,
  kingWave: (painter, wave, sheets) => drawWaveStrip(painter, sheets, wave),
  kingBomb: drawBomb,
  kingBombBack: drawBombBack,
  kingSteam: (painter, joint, sheets) => drawSteamColumn(painter, sheets, joint),
  kingFlood: drawFlood,
};

export const PRESSURE_KING_MARKS = { kingBomb: drawBombMark, kingSteam: drawJointMark };
