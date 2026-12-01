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

// where the sprite lies: a raiders' boat in from the right is turned round, its deck with it
function placeOf(image, boat) {
  const sprite = BOAT_KINDS[boat.kind];
  const turned = boat.side > 0;
  const deckLeft = turned ? image.width - sprite.deckLeft - sprite.width : sprite.deckLeft;

  return { x: Math.round(boat.x - deckLeft), y: boat.y - sprite.topY, turned };
}

// the raiders' boats come alongside on the far side of the convoy, so they are drawn behind it
const farSideFirst = (boats) => [
  ...boats.filter((boat) => boat.raiders),
  ...boats.filter((boat) => !boat.raiders),
];

export function drawBoats(painter, { boats, cameraX, sheets, tick }) {
  for (const boat of farSideFirst(boats ?? [])) {
    const onScreen = boat.x + boat.width + 60 > cameraX && boat.x - 60 < cameraX + VIEW_WIDTH;
    if (onScreen && sheets.ready[boat.kind]) {
      const image = sheets.images[boat.kind];
      const place = placeOf(image, boat);
      // a boat in the raiders' lane, further off, meets the water as much higher as its deck is
      const waterline = LAKE.swell - (BOAT_DECK_Y - boat.y);
      drawReflection(painter.context, image, place, waterline);
      drawSprite(painter.context, image, place);
      drawWaterline(painter, { place, width: image.width, tick, foam: FX_COLORS.foam, waterline });
    }
  }
}
