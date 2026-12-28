import { VIEW_WIDTH } from '../../config.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { BOAT_DECK_Y, BOAT_KINDS } from '../../data/boats.js';
import { washNamed } from '../../data/lake-washes.js';
import { picturesUnder } from '../../data/preah-khan-boats.js';
import { filesIn, loadSheets } from '../load-sheets.js';
import { loadStoneParts } from './bc-boats/load-parts.js';
import { STONE_BOATS } from './bc-boats/stone-boats.js';
import { duskShare } from './boat-dusk.js';
import { drawFlecks, drawFounderFoam } from './boat-flecks.js';
import { farSideFirst, goesDown, kindDrawn, placeOf } from './boat-pictures.js';
import {
  drawReflection,
  drawSinkFoam,
  drawSprite,
  drawUnderWay,
  drawWaterline,
} from './boat-water.js';
import { sailing, waterlineOf } from './boats-under-way.js';
import { drawHullLaps } from './gallop/hull-laps.js';
import { drawRaftLaps } from './raft-laps.js';

const DIRECTORY = 'assets/sprites/boats/';

// a kind's own picture goes by its name, the ones drawn under it by their files
const BOAT_SPRITES = {
  ...BOAT_KINDS,
  ...Object.fromEntries(picturesUnder(BOAT_KINDS).map((file) => [file, { file }])),
};

export const loadBoatSprites = (loaders) => ({
  ...loadSheets(loaders, filesIn(DIRECTORY, BOAT_SPRITES)),
  parts: loadStoneParts(loaders),
});

const isCutOff = ({ kind }, wash) => wash.opaque || BOAT_KINDS[kind].astern;

// a wreck going down is cut off at the waterline, so it sinks into the lake, not through it, and so
// is every hull in water nothing is seen through, or too far off for the road's clear water to lie over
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

// flecks part and slip on their own under a hull that sails; in clear water she shows it otherwise
function drawFoam(painter, hull, wash) {
  const { ripples, calm } = BOAT_KINDS[hull.boat.kind];
  if (ripples) {
    drawRaftLaps(painter, hull);
    return;
  }

  if (wash.flecks) {
    drawFlecks(painter, hull);
    return;
  }

  // even dashes would read as stitching across a hull seen whole under the water
  const drawLine = wash.seenInto ? drawHullLaps : drawWaterline;
  drawLine(painter, hull);
  if (calm && sailing(hull.boat)) {
    drawUnderWay(painter, hull);
  }
}

// the water churns over her as she goes, but for one that never threw any up (`calm`)
function drawGoingDown(painter, { image, hull, wash }) {
  drawAfloat(painter.context, { image, place: hull.place, waterline: hull.waterline });
  if (!hull.calm) {
    const drawChurn = wash.flecks ? drawFounderFoam : drawSinkFoam;
    drawChurn(painter, hull);
  }
}

// where one sees into the water by the road, a hull's mirror would lie over the hull itself
const isMirrored = ({ kind, y }, wash) =>
  !BOAT_KINDS[kind].likeness && (!wash.seenInto || y < BOAT_DECK_Y);

function drawBoat(painter, { boat, sheets, tick, wash }) {
  const name = kindDrawn(boat);
  const [image, kind] = [sheets.images[name], BOAT_KINDS[name]];
  const place = placeOf(image, { boat, picture: kind, kind, tick });
  // a boat in the raiders' lane, further off, meets the water as much higher as its deck is
  const waterline = waterlineOf(boat);
  const { width } = place;
  const { calm } = BOAT_KINDS[boat.kind];
  const hull = { boat, place, width, tick, foam: FX_COLORS[wash.foam], waterline, calm };
  if (goesDown(boat)) {
    drawGoingDown(painter, { image, hull, wash });
    return;
  }

  if (isMirrored(boat, wash)) {
    drawReflection(painter.context, image, place, waterline);
  }

  if (isCutOff(boat, wash)) {
    drawAfloat(painter.context, { image, place, waterline });
  } else {
    drawSprite(painter.context, image, place);
  }

  drawDusk(painter.context, { boat, sheets, place, waterline });
  drawFoam(painter, hull, wash);
}

// a cart on a dry bed, or the beast that carries a deck: its pictures one over the other
function drawDry(painter, { boat, sheets, tick }) {
  const name = kindDrawn(boat);
  const kind = BOAT_KINDS[name];
  const under = (kind.under ?? []).map((picture) => [sheets.images[picture.file], picture]);
  for (const [image, picture] of [...under, [sheets.images[name], kind]]) {
    const place = placeOf(image, { boat, picture, kind, tick });
    if (place.frame !== null) {
      drawSprite(painter.context, image, place);
    }
  }
}

export function drawBoats(painter, { boats, cameraX, sheets, tick, wash = washNamed() }) {
  for (const boat of farSideFirst(boats ?? [])) {
    const onScreen = boat.x + boat.width + 60 > cameraX && boat.x - 60 < cameraX + VIEW_WIDTH;
    const stone = STONE_BOATS[BOAT_KINDS[boat.kind].drawn];
    if (stone) {
      stone(painter, { boat, sheets, tick, cameraX });
    } else if (onScreen && sheets.ready[kindDrawn(boat)]) {
      const draw = boat.dry ? drawDry : drawBoat;
      draw(painter, { boat, sheets, tick, wash });
    }
  }
}
