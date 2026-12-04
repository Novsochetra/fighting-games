import { VIEW_HEIGHT } from '../../config.js';
import { TILE, drawCell, tileHash } from './tile-cells.js';

const FILL_COURSES = 2;

// about two cells in three carry roots, moss or a drip under them
const hangs = (seed) => seed % 3 !== 0;

function ends(column, { first, last }) {
  if (column === first) {
    return 'L';
  }

  return column === last ? 'R' : '';
}

// a block one course tall is a ledge: its own end pieces and a middle in two looks
function ledgePiece(side) {
  return side ? `ledge${side}` : 'ledgeM';
}

function topPiece(side) {
  return side ? `cap${side}` : 'top';
}

// the courses of a block taller than one: its top, its sides, its body and its underside
function coursePiece(side, { course, courses }) {
  if (course === 0) {
    return topPiece(side);
  }

  if (course === courses - 1) {
    return `under${side}`;
  }

  if (side) {
    return `face${side}`;
  }

  return course <= FILL_COURSES ? 'fill' : 'deep';
}

function drawHang(context, kit, { column, y }) {
  const seed = tileHash(column, y + TILE);
  if (hangs(seed)) {
    drawCell(context, kit, { piece: 'hang', seed, x: column * TILE, y });
  }
}

function drawMassColumn(context, kit, { column, side, mass, courses }) {
  for (let course = 0; course < courses; course++) {
    const y = mass.top + course * TILE;
    const piece = courses === 1 ? ledgePiece(side) : coursePiece(side, { course, courses });
    if (y + TILE > 0 && y < VIEW_HEIGHT) {
      drawCell(context, kit, { piece, seed: tileHash(column, y), x: column * TILE, y });
    }
  }

  drawHang(context, kit, { column, y: mass.top + courses * TILE });
}

// a block standing free of the ground (an overhang, a ceiling, a floating ledge), laid on the
// world's columns from its top down in whole courses
export function drawMass(context, kit, mass) {
  const first = Math.floor(mass.from / TILE);
  const last = Math.ceil(mass.to / TILE) - 1;
  const courses = Math.max(1, Math.round((mass.bottom - mass.top) / TILE));
  for (let column = first; column <= last; column++) {
    const side = ends(column, { first, last });
    drawMassColumn(context, kit, { column, side, mass, courses });
  }
}

// a back wall's own painting (its `extra`, by name) tiles sideways from its left end, its bottom
// row on the wall's bottom, cut to the wall
function drawBackTexture(context, piece, back) {
  const { image } = piece;
  context.save();
  context.beginPath();
  context.rect(back.from, back.top, back.to - back.from, back.bottom - back.top);
  context.clip();

  for (let x = back.from; x < back.to; x += image.width) {
    context.drawImage(image, x, back.bottom - image.height);
  }

  context.restore();
}

// a cave's back wall, its stones in any order, and its own painting over them if it names one
export function drawBack(context, kit, { back, textures, shading }) {
  const first = Math.floor(back.from / TILE);
  const last = Math.ceil(back.to / TILE) - 1;
  for (let column = first; column <= last; column++) {
    for (let y = back.top; y < back.bottom; y += TILE) {
      drawCell(context, kit, { piece: 'back', seed: tileHash(column, y), x: column * TILE, y });
    }
  }

  const texture = textures?.[back.extra];
  if (texture?.ready) {
    drawBackTexture(context, texture, back);
  }

  shadeBack(context, back, shading);
  capBack(context, kit, back);
}

// a back wall stands in the shade behind the ground, darker than the stone in front of it
// (`backShade` of the kit)
function shadeBack(context, back, shading) {
  if (!shading?.backShade) {
    return;
  }

  context.globalAlpha = shading.backShade;
  context.fillStyle = shading.color;
  context.fillRect(back.from, back.top, back.to - back.from, back.bottom - back.top);
  context.globalAlpha = 1;
}

// a back wall open to the sky ends in a broken course of its stone, never on a straight line
// (`cap`, the back's sixth value)
function capBack(context, kit, back) {
  if (!back.cap) {
    return;
  }

  const first = Math.floor(back.from / TILE);
  const last = Math.ceil(back.to / TILE) - 1;
  for (let column = first; column <= last; column++) {
    const seed = tileHash(column, back.top);
    if (seed % 4) {
      const y = back.top - TILE + (seed % 3 === 0 ? TILE / 2 : 0);
      drawCell(context, kit, { piece: seed % 2 ? 'top' : 'capR', seed, x: column * TILE, y });
    }
  }
}
