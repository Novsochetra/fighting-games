import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { enemySheetReady } from '../fighters/enemy-sheets.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { VIEW_WIDTH } from '../../config.js';
import { easeOutCubic } from '../../lib/math.js';
import { reedShape, reedsShown } from '../../sim/hazards/reeds.js';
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
// how far over the water a reed stands, and the ticks one takes to come up
const REED_HIGH = 27;
const COMES_UP = 26;

const makeAt = (x) => Math.round(x / STRETCH) % MAKES;

// a road with reeds of its own (`look`, a strip in the same order) says which make stands where (`shape`)
function drawTell(painter, sheets, { x, y, time, stirred, look, shape }) {
  const name = look ?? 'reedTell';
  const make = look ? shape % MAKES : makeAt(x);
  const beat = Math.floor((time + Math.round(x)) / FX_SPRITES[name].ticks) % HALF;
  drawFxFrame(painter, sheets, {
    name,
    frame: (make * 2 + (stirred ? 1 : 0)) * HALF + beat,
    x,
    y,
    scale: SCALE,
  });
}

function overWater({ context }, { x, y }, draw) {
  context.save();
  context.beginPath();
  context.rect(x - REACH, y - REACH * 2, REACH * 2, REACH * 2 + 2);
  context.clip();
  draw();
  context.restore();
}

// one that was not there before its diver was called (`late`) comes up out of the water over him
export function drawReed(painter, lurker, sheets) {
  if (lurker.rise) {
    return;
  }

  const { late, time, x, y } = lurker;
  const under = late ? Math.round(REED_HIGH * (1 - easeOutCubic(Math.min(1, time / COMES_UP)))) : 0;
  const draw = () => drawTell(painter, sheets, { ...lurker, y: y + under, stirred: true });
  if (under > 0) {
    overWater(painter, { x, y }, draw);
  } else {
    draw();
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
  const frame = [strip, strip === 'hop' ? 0 : 1];
  overWater(painter, { x, y }, () =>
    drawEnemyFrame(painter, enemySheets, { id, frame, x, y: rise.y, facing: direction }),
  );
}

function spotsAhead(mission, { zoneIndex, waveIndex }) {
  return mission.zones.flatMap((zone, index) =>
    zone.waves
      .filter((_, wave) => index > zoneIndex || (index === zoneIndex && wave > waveIndex))
      .flatMap((wave) => reedsShown(mission, wave)),
  );
}

const ownReed = (mission, x) =>
  mission.reedLook ? { look: mission.reedLook, shape: reedShape(mission, x) } : {};

export function drawReedsAhead(painter, { game, mission, sheets, cameraX }) {
  for (const x of spotsAhead(mission, game.stage)) {
    const seen = x > cameraX - REACH && x < cameraX + VIEW_WIDTH + REACH;
    const y = seen ? waterRowAt(game.terrain, x) : null;
    if (y !== null) {
      const reed = { x, y, time: game.tickCount, ...ownReed(mission, x) };
      drawTell(painter, sheets, { ...reed, stirred: false });
    }
  }
}
