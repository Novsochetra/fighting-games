import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BRIDGE_BOAT_KINDS, BRIDGE_BOATS } from '../../data/bridge-boats.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { seatX } from '../../sim/hazards/bridge-boats.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { enemySheetReady } from '../fighters/enemy-sheets.js';
import { drawSprite, drawUnderWay, drawWaterline } from './boat-water.js';

const { kind: KIND, deckY, waterline } = BRIDGE_BOATS;
const { width, deckLeft, topY } = BRIDGE_BOAT_KINDS[KIND];
const FOAM = 'jadeFoam';
const BREATH = 12;

// it rides low on the river, a pixel up and down
const bobOf = (boat, tick) => Math.round(0.8 * Math.sin(tick * 0.06 + boat.index * 2));

function stripOf(sprite, man, tick) {
  const { strips } = ENEMY_SPRITES[sprite];
  if (!man.leap) {
    return ['idle', Math.floor(tick / BREATH + man.seat * 2) % strips.idle.frames];
  }

  return strips.hop ? ['hop', 0] : ['attack', 1];
}

function drawMan(painter, { boat, man, enemySheets, tick }) {
  const id = ENEMY_TYPES[man.kind].sprite;
  if (!enemySheetReady(enemySheets, id)) {
    return;
  }

  drawEnemyFrame(painter, enemySheets, {
    id,
    frame: stripOf(id, man, tick),
    x: man.leap?.x ?? seatX(boat, man.seat),
    y: man.leap?.y ?? deckY + bobOf(boat, tick),
    facing: -boat.side,
  });
}

function drawBoat(painter, { boat, image, tick }) {
  const turned = boat.side > 0;
  const left = turned ? image.width - deckLeft - width : deckLeft;
  const place = {
    x: Math.round(boat.x - left),
    y: deckY - topY + bobOf(boat, tick),
    turned,
  };
  const water = { place, width: image.width, tick, foam: FX_COLORS[FOAM], waterline };

  drawSprite(painter.context, image, place);
  drawWaterline(painter, water);
  if (!turned && boat.state === 'racing') {
    drawUnderWay(painter, water);
  }
}

// the raiders' boats lie on the near side of the bridge, before its posts and under its floor, their
// men standing in them until each leaps up
export function drawBridgeBoats(painter, { game, view, cameraX }) {
  if (!game.bridgeBoats?.length) {
    return;
  }

  const tick = game.tickCount;
  const image = view.boatSheets.images[KIND];
  for (const boat of game.bridgeBoats) {
    const seen = boat.x + width + 40 > cameraX && boat.x - 40 < cameraX + VIEW_WIDTH;
    if (seen && view.boatSheets.ready[KIND]) {
      drawBoat(painter, { boat, image, tick });
      for (const man of boat.crew) {
        drawMan(painter, { boat, man, enemySheets: view.enemySheets, tick });
      }
    }
  }
}
