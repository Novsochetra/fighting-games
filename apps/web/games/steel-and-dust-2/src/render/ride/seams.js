import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';

// a zone scrolled past on a ride is cut to its own screen; where that edge meets the shaft its
// ground runs on as the shaft's own masonry: under a zone, courses of its stone darkening with
// depth, then a ragged underside hung with roots; over a zone, a ragged course of the same stone.
// A hole the heroes fell through (`gap`) stays open all the way
const COURSES = 3;
const DARKEN = [0.12, 0.28, 0.44];
const OPENING_FADE = 64;

function columnsOf(cameraX) {
  const first = Math.floor(cameraX / TILE);

  return Array.from({ length: VIEW_WIDTH / TILE + 2 }, (_, i) => first + i);
}

const pieceOf = (seed, course) => (course === 0 && seed % 2 ? 'fill' : 'deep');

// a cell is picked by its place in the masonry, never by its row of the screen: the seam scrolls
// with the ride, and its stones would change places every tick
function drawCourse(painter, kit, { column, x, y, course, shade }) {
  const seed = tileHash(column, course);
  drawCell(painter.context, kit, { piece: pieceOf(seed, course), seed, x, y });

  painter.alpha(DARKEN[course]).use(shade).rect(x, y, TILE, TILE);
  painter.alpha(1);
}

function drawUnderColumn(painter, kit, { column, x, edge, shade }) {
  for (let course = 0; course < COURSES; course++) {
    drawCourse(painter, kit, { column, x, y: edge + course * TILE, course, shade });
  }

  const y = edge + COURSES * TILE;
  drawCell(painter.context, kit, { piece: 'under', seed: tileHash(column, COURSES), x, y });

  if (tileHash(column, COURSES + 1) % 3) {
    const seed = tileHash(column, COURSES + 2);
    drawCell(painter.context, kit, { piece: 'hang', seed, x, y: y + TILE });
  }
}

const inGap = (gap, x) => Boolean(gap) && x + TILE > gap.from && x < gap.to;

function drawUnder(painter, kit, { cameraX, edge, gap, shade }) {
  for (const column of columnsOf(cameraX)) {
    const x = column * TILE - cameraX;
    if (!inGap(gap, x)) {
      drawUnderColumn(painter, kit, { column, x, edge, shade });
    }
  }
}

function drawOver(painter, kit, { cameraX, edge }) {
  for (const column of columnsOf(cameraX)) {
    const x = column * TILE - cameraX;
    const seed = tileHash(column, 0);
    const ragged = seed % 3 === 0 ? TILE / 2 : 0;
    drawCell(painter.context, kit, { piece: 'deep', seed, x, y: edge - TILE + ragged });
  }
}

// `edge` is the row of the screen the zone's picture ends on, `below` whether the shaft is under it
export function drawSeam(painter, { kit, cameraX, edge, below, gap, shade }) {
  if (!kit || edge < -TILE * (COURSES + 2) || edge > VIEW_HEIGHT + TILE) {
    return;
  }

  if (below) {
    drawUnder(painter, kit, { cameraX, edge, gap, shade });
  } else {
    drawOver(painter, kit, { cameraX, edge });
  }
}

const middleOf = (deck, image) => Math.round(deck.x + deck.width / 2 - image.width / 2);

function drawOpeningPictures(context, { art, deck, top }) {
  context.drawImage(art.shaft.image, middleOf(deck, art.shaft.image), top);
  if (art.curb?.ready) {
    const { image } = art.curb;
    context.drawImage(image, middleOf(deck, image), top - Math.round(image.height / 2));
  }
}

// a lift comes up through an opening in the zone above, as wide as its deck and a little more:
// dark down the shaft, the stone's ends on either side of its mouth
export function drawLiftOpening(painter, { kit, deck, top, bottom, colors, art = null }) {
  if (bottom <= top) {
    return;
  }

  if (art?.shaft?.ready) {
    drawOpeningPictures(painter.context, { art, deck, top });

    return;
  }

  const left = deck.x - 8;
  const width = deck.width + 16;
  painter.use(colors.shaft).rect(left, top, width, bottom - top);

  painter.use(colors.wash);
  for (let y = top; y < bottom; y += 2) {
    painter.alpha(0.5 * Math.max(0, 1 - (y - top) / OPENING_FADE)).rect(left, y, width, 1);
    for (let x = left + ((y >> 1) % 2); x < left + width; x += 2) {
      painter.rect(x, y + 1, 1, 1);
    }
  }

  painter.alpha(1);

  if (kit) {
    drawCell(painter.context, kit, { piece: 'capR', seed: 0, x: left - TILE, y: top });
    drawCell(painter.context, kit, { piece: 'capL', seed: 0, x: left + width, y: top });
  }
}

// laid over the courses carried under the zone left, so the hole has ragged sides rather than
// their straight ends
export function drawHoleShaft(painter, { picture, gap, edge }) {
  if (!picture?.ready || !gap) {
    return;
  }

  const { image } = picture;
  const left = Math.round((gap.from + gap.to) / 2 - image.width / 2);
  for (let y = edge; y < edge + (COURSES + 2) * TILE; y += image.height) {
    painter.context.drawImage(image, left, y);
  }
}
