import { VIEW_WIDTH } from '../../config.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { BOAT_KINDS, LAKE, BOAT_DECK_Y, downOf, emptyOf, wreckOf } from '../../data/boats.js';
import { washNamed } from '../../data/lake-washes.js';
import { ridesBoat } from '../../sim/hazards/boat-motion.js';
import { duskShare } from './boat-dusk.js';
import { drawFlecks, drawFounderFoam } from './boat-flecks.js';
import { drawReflection, drawSinkFoam, drawSprite, drawWaterline } from './boat-water.js';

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

const DRAWN_AS = { sinking: wreckOf, foundering: downOf };
const isManned = (boat) =>
  boat.raiders?.some((raider) => raider.aboard === boat || ridesBoat(boat, raider));

function kindDrawn(boat) {
  const { kind, state } = boat;
  if (DRAWN_AS[state]) {
    return DRAWN_AS[state](kind);
  }

  return BOAT_KINDS[kind].inside && !isManned(boat) ? emptyOf(kind) : kind;
}

// where the sprite lies, and which frame of one that tips as she goes down: a raiders' boat in from
// the right is turned round, its deck with it
function placeOf(image, boat) {
  const sprite = BOAT_KINDS[kindDrawn(boat)];
  const { frames } = sprite;
  const width = image.width / (frames ?? 1);
  const turned = boat.side > 0;
  const deckLeft = turned ? width - sprite.deckLeft - sprite.width : sprite.deckLeft;
  const sink = Math.round(boat.sink ?? 0);

  return {
    x: Math.round(boat.x - deckLeft),
    y: boat.y - sprite.topY + sink,
    turned,
    width,
    ...(frames && { frame: Math.min(frames - 1, Math.floor((boat.tilt ?? 0) * frames)) }),
  };
}

// the raiders' boats come alongside on the far side of the convoy, so they are drawn behind it
const farSideFirst = (boats) => [
  ...boats.filter((boat) => boat.raiders),
  ...boats.filter((boat) => !boat.raiders),
];

// a wreck going down is cut off at the waterline, so it sinks into the lake, not through it, and so
// is every hull in water nothing is seen through
function drawAfloat(context, { image, place, waterline }) {
  context.save();
  context.beginPath();
  context.rect(place.x, place.y, place.width, waterline + 2 - place.y);
  context.clip();
  drawSprite(context, image, place);
  context.restore();
}

// in the storm her lamp alone lights her: her picture there lies over her own, row for row
function drawDusk(context, { boat, sheets, place, waterline }) {
  const share = duskShare(boat);
  const kind = BOAT_KINDS[boat.kind].dusk?.kind;
  if (share <= 0 || !sheets.ready[kind]) {
    return;
  }

  context.save();
  context.globalAlpha = share;
  drawAfloat(context, { image: sheets.images[kind], place, waterline });
  context.restore();
}

const goesDown = ({ state }) => state === 'sinking' || state === 'foundering';

// the water churns over her as she goes, but for one that never threw any up (`calm`)
function drawGoingDown(painter, { image, hull, wash }) {
  drawAfloat(painter.context, { image, place: hull.place, waterline: hull.waterline });
  if (!hull.calm) {
    const drawFoam = wash.flecks ? drawFounderFoam : drawSinkFoam;
    drawFoam(painter, hull);
  }
}

function drawBoat(painter, { boat, sheets, tick, wash }) {
  const image = sheets.images[kindDrawn(boat)];
  const place = placeOf(image, boat);
  // a boat in the raiders' lane, further off, meets the water as much higher as its deck is
  const waterline = LAKE.swell - (BOAT_DECK_Y - boat.y);
  const { width } = place;
  const { calm } = BOAT_KINDS[boat.kind];
  const hull = { boat, place, width, tick, foam: FX_COLORS[wash.foam], waterline, calm };
  if (goesDown(boat)) {
    drawGoingDown(painter, { image, hull, wash });
    return;
  }

  drawReflection(painter.context, image, place, waterline);
  if (wash.opaque) {
    drawAfloat(painter.context, { image, place, waterline });
  } else {
    drawSprite(painter.context, image, place);
  }

  drawDusk(painter.context, { boat, sheets, place, waterline });

  const drawFoam = wash.flecks ? drawFlecks : drawWaterline;
  drawFoam(painter, hull);
}

export function drawBoats(painter, { boats, cameraX, sheets, tick, wash = washNamed() }) {
  for (const boat of farSideFirst(boats ?? [])) {
    const onScreen = boat.x + boat.width + 60 > cameraX && boat.x - 60 < cameraX + VIEW_WIDTH;
    if (onScreen && sheets.ready[kindDrawn(boat)]) {
      drawBoat(painter, { boat, sheets, tick, wash });
    }
  }
}
