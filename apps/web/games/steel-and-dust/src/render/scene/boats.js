import { VIEW_WIDTH } from '../../config.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { BOAT_KINDS, LAKE, BOAT_DECK_Y } from '../../data/boats.js';
import { drawReflection, drawSprite, drawWaterline } from './boat-water.js';

const DIRECTORY = 'assets/sprites/boats/';

export function loadBoatSprites({ createImage, baseUrl }) {
  const sheets = { images: {}, ready: {} };
  for (const [kind, sprite] of Object.entries(BOAT_KINDS)) {
    const image = createImage();
    image.onload = () => {
      sheets.ready[kind] = true;
    };
    image.src = `${baseUrl}${DIRECTORY}${sprite.file}`;
    sheets.images[kind] = image;
  }

  return sheets;
}

const kindDrawn = (boat) => (boat.state === 'sinking' ? 'speedboatWreck' : boat.kind);

// where the sprite lies: a raiders' boat in from the right is turned round, its deck with it
function placeOf(image, boat) {
  const sprite = BOAT_KINDS[kindDrawn(boat)];
  const turned = boat.side > 0;
  const deckLeft = turned ? image.width - sprite.deckLeft - sprite.width : sprite.deckLeft;
  const sink = Math.round(boat.sink ?? 0);

  return { x: Math.round(boat.x - deckLeft), y: boat.y - sprite.topY + sink, turned };
}

// the raiders' boats come alongside on the far side of the convoy, so they are drawn behind it
const farSideFirst = (boats) => [
  ...boats.filter((boat) => boat.raiders),
  ...boats.filter((boat) => !boat.raiders),
];

// a wreck going down is cut off at the waterline, so it sinks into the lake, not through it
function drawSinking(context, { image, place, waterline }) {
  context.save();
  context.beginPath();
  context.rect(place.x, place.y, image.width, waterline + 2 - place.y);
  context.clip();
  drawSprite(context, image, place);
  context.restore();
}

function drawBoat(painter, { boat, sheets, tick }) {
  const image = sheets.images[kindDrawn(boat)];
  const place = placeOf(image, boat);
  // a boat in the raiders' lane, further off, meets the water as much higher as its deck is
  const waterline = LAKE.swell - (BOAT_DECK_Y - boat.y);
  if (boat.state === 'sinking') {
    drawSinking(painter.context, { image, place, waterline });
    return;
  }

  drawReflection(painter.context, image, place, waterline);
  drawSprite(painter.context, image, place);
  drawWaterline(painter, { place, width: image.width, tick, foam: FX_COLORS.foam, waterline });
}

export function drawBoats(painter, { boats, cameraX, sheets, tick }) {
  for (const boat of farSideFirst(boats ?? [])) {
    const onScreen = boat.x + boat.width + 60 > cameraX && boat.x - 60 < cameraX + VIEW_WIDTH;
    if (onScreen && sheets.ready[kindDrawn(boat)]) {
      drawBoat(painter, { boat, sheets, tick });
    }
  }
}
