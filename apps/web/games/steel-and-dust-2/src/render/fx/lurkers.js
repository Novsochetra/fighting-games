import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { enemySheetReady } from '../fighters/enemy-sheets.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { VIEW_WIDTH } from '../../config.js';
import { waterRowAt } from '../../sim/hazards/water-spots.js';
import { drawFxFrame } from './fx-sheets.js';

// a game pixel to each of the strip's own; for each make of reed the first half of its frames is the
// reed alone, the second with the diver's bubbles round it
const SCALE = 2;
const MAKES = 3;
const HALF = FX_SPRITES.reedTell.frames / MAKES / 2;
// two reeds this far apart are not of one make: four alike in a cave read as posts
const STRETCH = 44;
const REACH = 90;

const makeAt = (x) => Math.round(x / STRETCH) % MAKES;

function drawTell(painter, sheets, { x, y, time, stirred }) {
  const beat = Math.floor((time + Math.round(x)) / FX_SPRITES.reedTell.ticks) % HALF;

  drawFxFrame(painter, sheets, {
    name: 'reedTell',
    frame: (makeAt(x) * 2 + (stirred ? 1 : 0)) * HALF + beat,
    x,
    y,
    scale: SCALE,
  });
}

export function drawReed(painter, lurker, sheets) {
  if (!lurker.rise) {
    drawTell(painter, sheets, { ...lurker, stirred: true });
  }
}

// up to the edge of the floor he comes out of the water by himself, cut off at its line; from there
// he is a fighter and drawn as one
export function drawRisingDiver(painter, lurker, _fxSheets, { enemySheets }) {
  const id = ENEMY_TYPES[lurker.raiderKind].sprite;
  if (!lurker.rise || lurker.raider || !enemySheetReady(enemySheets, id)) {
    return;
  }

  const { x, y, rise, direction } = lurker;
  const strip = ENEMY_SPRITES[id].strips.hop ? 'hop' : 'attack';
  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(x - REACH, y - REACH * 2, REACH * 2, REACH * 2 + 2);
  context.clip();
  drawEnemyFrame(painter, enemySheets, {
    id,
    frame: [strip, strip === 'hop' ? 0 : 1],
    x,
    y: rise.y,
    facing: direction,
  });
  context.restore();
}

function spotsAhead({ zones }, { zoneIndex, waveIndex }) {
  return zones.flatMap((zone, index) =>
    zone.waves
      .filter((_, wave) => index > zoneIndex || (index === zoneIndex && wave > waveIndex))
      .flatMap(({ ambush, spots }) => (ambush === 'surface' && spots) || []),
  );
}

export function drawReedsAhead(painter, { game, mission, sheets, cameraX }) {
  for (const x of spotsAhead(mission, game.stage)) {
    const seen = x > cameraX - REACH && x < cameraX + VIEW_WIDTH + REACH;
    const y = seen ? waterRowAt(game.terrain, x) : null;
    if (y !== null) {
      drawTell(painter, sheets, { x, y, time: game.tickCount, stirred: false });
    }
  }
}
