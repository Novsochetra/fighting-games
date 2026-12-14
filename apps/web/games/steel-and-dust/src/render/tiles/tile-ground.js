import { GROUND_Y, VIEW_HEIGHT } from '../../config.js';
import { STEP_UP, groundAt, waterAt } from '../../sim/stage/terrain.js';
import { TILE, drawCell, pairedCell, tileHash } from './tile-cells.js';

// the courses under a top: two of fill, then the darker deep ones on down
const FILL_COURSES = 2;
const OPEN = Infinity;

// each column of tiles stands on the height table under its middle; a gap open to the air or to
// water has no ground in it to draw
export function surfaceOf(terrain, column) {
  const x = column * TILE + TILE / 2;

  return waterAt(terrain, x) ? OPEN : groundAt(terrain, x);
}

// the top block: a cap where the ground drops away beside it, an inner corner where a taller face
// rises beside it, otherwise one of the plain tops
function topPiece({ y, left, right }) {
  if (left > y + STEP_UP) {
    return 'capL';
  }

  if (right > y + STEP_UP) {
    return 'capR';
  }

  if (left < y - STEP_UP) {
    return 'innerL';
  }

  return right < y - STEP_UP ? 'innerR' : 'top';
}

function bodyPiece(course, shading) {
  if (course > FILL_COURSES) {
    return 'deep';
  }

  return shading?.fillCourses ? `fill${course}` : 'fill';
}

// a course whose side stands over the lower ground beside it shows its face
function coursePiece({ left, right, shading }, { course, top }) {
  if (left > top) {
    return 'faceL';
  }

  if (right > top) {
    return 'faceR';
  }

  return bodyPiece(course, shading);
}

// a lone block half a block off the courses is a stair's tread, laid as a half block (painted in
// its cell's top half); a run at that height is paved like any other, its courses half a block off
function drawTop(context, kit, place) {
  const { column, y, left, right } = place;
  const seed = tileHash(column, y);
  const offGrid = (((GROUND_Y - y) % TILE) + TILE) % TILE;
  if (offGrid === TILE / 2 && left !== y && right !== y) {
    drawCell(context, kit, { piece: 'half', seed, x: column * TILE, y });

    return y + TILE / 2;
  }

  const piece = topPiece(place);
  drawTopCell(context, kit, { piece, seed, x: column * TILE, y, capRows: place.shading?.capRows });
  drawRim(context, { piece, x: column * TILE, y }, place.shading);

  return y + TILE;
}

// a kit whose top is only a rail over its courses (`capRows`: a ship's rail and wale) lays a plain
// top's cell as a fill with the rail over it, so the strakes run on at one row from deck to deck
function drawTopCell(context, kit, { piece, seed, x, y, capRows }) {
  if (!capRows || piece !== 'top') {
    drawCell(context, kit, { piece, seed, x, y });

    return;
  }

  drawCell(context, kit, { piece: 'fill', seed, x, y });

  context.save();
  context.beginPath();
  context.rect(x, y, TILE, capRows);
  context.clip();
  drawCell(context, kit, { piece, seed, x, y });
  context.restore();
}

// the low sun from the upper left lays a warm rim along every top and down the left end of a run
// (`rim` of the kit, how strong, in the road's rim colour)
function drawRim(context, { piece, x, y }, shading) {
  if (!shading?.rim || !shading.rimColor) {
    return;
  }

  context.globalAlpha = shading.rim;
  context.fillStyle = shading.rimColor;
  context.fillRect(x, y, TILE, 1);
  if (piece === 'capL') {
    context.fillRect(x, y, 1, TILE);
  }

  context.globalAlpha = 1;
}

// a tall body fades into shade toward the bottom of the screen, a step darker each course past the
// fill (`depthShade` of the kit, up to `depthMax`), in the road's own shade colour
function shadeCourse(context, { x, top, course }, shading) {
  const steps = course - FILL_COURSES;
  if (!shading?.depthShade || !shading.color || steps <= 0) {
    return;
  }

  context.globalAlpha = Math.min(shading.depthMax ?? 1, steps * shading.depthShade);
  context.fillStyle = shading.color;
  context.fillRect(x, top, TILE, TILE);
  context.globalAlpha = 1;
}

// a kit laid with `deepFrom: 'neighbours'` counts its courses from the lowest ground within two
// blocks either side, so a tall, narrow rise turns deep on the same row as the ground beside it
// instead of hanging a dark block into the lighter courses there
const NEIGHBOURS = 2;

function baseOf(terrain, { column, y, shading }) {
  if (shading?.deepFrom !== 'neighbours') {
    return y;
  }

  let base = y;
  for (let near = column - NEIGHBOURS; near <= column + NEIGHBOURS; near++) {
    const surface = surfaceOf(terrain, near);
    if (surface !== OPEN) {
      base = Math.max(base, surface);
    }
  }

  return base;
}

// above the lowest ground near it a rise keeps to its fill, taking turns between its pieces
function courseOf({ y, base }, { course, top }) {
  const counted = Math.round((top - base) / TILE);
  if (base === y || counted >= 1) {
    return base === y ? course : counted;
  }

  return ((course - 1) % FILL_COURSES) + 1;
}

const PAIRED = new Set(['fill', 'fill1', 'fill2', 'deep']);

function bodySeed(place, { piece, top }) {
  return place.shading?.pairs && PAIRED.has(piece)
    ? pairedCell(piece, place.column, top)
    : tileHash(place.column, top);
}

function drawColumn(context, kit, place) {
  let top = drawTop(context, kit, place);

  const x = place.column * TILE;
  for (let laid = 1; top < VIEW_HEIGHT; laid++) {
    const course = courseOf(place, { course: laid, top });
    const piece = coursePiece(place, { course, top });
    drawCell(context, kit, { piece, seed: bodySeed(place, { piece, top }), x, y: top });
    shadeCourse(context, { x, top, course }, place.shading);
    top += TILE;
  }
}

// the ground of the columns from `fromColumn` to `toColumn`, block by block, the way the height
// table has it, so what is drawn is what the fighters stand on
export function drawTileGround(context, kit, { terrain, fromColumn, toColumn, shading }) {
  for (let column = fromColumn; column < toColumn; column++) {
    const y = surfaceOf(terrain, column);
    if (y !== OPEN) {
      const left = surfaceOf(terrain, column - 1);
      const right = surfaceOf(terrain, column + 1);
      const base = baseOf(terrain, { column, y, shading });
      drawColumn(context, kit, { column, y, left, right, shading, base });
    }
  }
}
