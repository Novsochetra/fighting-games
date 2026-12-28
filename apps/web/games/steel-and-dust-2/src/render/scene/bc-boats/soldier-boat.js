import { VIEW_WIDTH } from '../../../config.js';
import { BOAT_KINDS, LAKE } from '../../../data/boats.js';
import { drawSprite } from '../boat-water.js';
import { drawBowWave, drawBrokenMirror, drawFoamLine, drawWake } from './water.js';

// a soldier's bust, from the middle of his niche and the deck's row
const BUST = { x: -7, y: 3 };
const REACH = 30;

function drawBusts(painter, boat, image) {
  for (const home of (boat.homes ?? []).filter((one) => one.state === 'asleep')) {
    painter.context.drawImage(image, Math.round(home.x) + BUST.x, boat.y + BUST.y);
  }
}

function drawHullWater(painter, { boat, tick }) {
  const span = { from: boat.x - REACH, to: boat.x + boat.width + REACH, tick };
  drawFoamLine(painter, { ...span, row: LAKE.swell });
  drawBrokenMirror(painter, { ...span, row: LAKE.swell + 8 });
  if (boat.state === 'docked') {
    return;
  }

  const way = (boat.state === 'leaving') === boat.side > 0 ? 1 : -1;
  const [lead, trail] = way > 0 ? [span.to, span.from] : [span.from, span.to];
  drawBowWave(painter, { x: lead, row: LAKE.swell, way, tick });
  drawWake(painter, { x: trail, row: LAKE.swell + 1, way, tick });
}

export function drawSoldierBoat(painter, { boat, sheets, tick, cameraX }) {
  if (boat.x + boat.width + 60 < cameraX || boat.x - 60 > cameraX + VIEW_WIDTH) {
    return;
  }

  const sprite = BOAT_KINDS[boat.kind];
  const image = sheets.images[boat.kind];
  const turned = boat.side > 0;
  const deckLeft = turned ? image.width - sprite.deckLeft - sprite.width : sprite.deckLeft;
  const place = { x: Math.round(boat.x - deckLeft), y: boat.y - sprite.topY, turned };
  drawSprite(painter.context, image, place);
  drawBusts(painter, boat, sheets.parts.bust);
  drawHullWater(painter, { boat, tick });
}
