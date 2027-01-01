import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { HALF } from './auto-grid.js';
import { layWorldTile } from './strip-cells.js';
import { cellAt } from './strip-rims.js';
import { TILE } from './tile-cells.js';

// a corner's whole stones are two blocks wide and tall, the corner in their middle
const SPAN = TILE * 2;
// a run ends anywhere in its painting, so beside a corner its last stone is cut: this much of each
// run gives way to the corner's own, from under its rim on
const ARM = 8;
const RIM = 4;

// each inner corner by the way from its open half block to the solid ones, as they lie in the picture
const INNER = [
  { down: 1, across: 1 },
  { down: 1, across: -1 },
  { down: -1, across: 1 },
  { down: -1, across: -1 },
];
// the lower outer ones come after them: the piece a block has there, and the way in from it
const LOWER = [
  { piece: 'bl', across: 1, side: 'left' },
  { piece: 'br', across: -1, side: 'right' },
];

const isOpen = (layer, index, row) => tileAt(layer, index, row) === EMPTY_TILE;
const isLaid = (layer, index, row) => tileAt(layer, index, row) > EMPTY_TILE;
const isMet = (layer, index, row) => tileAt(layer, index, row) !== EMPTY_TILE;

// a ledge of half a block has no room for the stones
const isInner = (layer, { index, row }, { down, across }) =>
  isLaid(layer, index + across, row) &&
  [index, index + across].every(
    (column) => isLaid(layer, column, row + down) && isMet(layer, column, row + down * 2),
  );

const span = (from, to) => [Math.min(from, to), Math.abs(to - from)];

function clearArm(context, { fill }, across, down) {
  const [[x, width], [y, height]] = [span(...across), span(...down)];
  layWorldTile(context, fill, { x, y, width, height });
}

function clearArms(context, look, { x, y, down, across }) {
  // thick slabs (`floorsRunOn`) lie on under the corner's stones, where a clean cut would show a step
  if (down < 0 || !look.shading.floorsRunOn) {
    clearArm(context, look, [x, x - across * ARM], [y + down * RIM, y + down * TILE]);
  }

  clearArm(context, look, [x + across * RIM, x + across * TILE], [y, y - down * ARM]);
}

// how far up the wall the stones go: its last half block is its own top's, so a low step keeps its slab
function armOf(layer, { index, row }, { down, across }) {
  const ways = [1, 2].map((far) => isLaid(layer, index + across, row - far * down));
  const [isTall, isWhole] = [ways[0], ways[0] && ways[1]];

  return HALF * (Number(isTall) + Number(isWhole));
}

// a roof only a block thick is its own slab too, which the end of the run under it must not wipe
const isUnderSlab = (layer, { index, row }, { down, across }) =>
  down < 0 && [index, index + across].some((column) => isOpen(layer, column, row - 3));

function drawInner(context, { layer, look, index, row }, face) {
  const { down, across } = INNER[face];
  const x = (layer.first + index + (across > 0 ? 1 : 0)) * TILE;
  const y = (row + (down > 0 ? 1 : 0)) * HALF;
  const arm = armOf(layer, { index, row }, { down, across });
  const top = down > 0 ? TILE - arm : 0;
  const tall = TILE + arm;
  if (arm === TILE && !isUnderSlab(layer, { index, row }, { down, across })) {
    clearArms(context, look, { x, y, down, across });
  }

  context.drawImage(
    ...[look.corner.image, face * SPAN, top, SPAN, tall],
    ...[x - TILE, y - TILE + top, SPAN, tall],
  );
}

function drawLower(context, { layer, look, index, row }, order) {
  const { across } = LOWER[order];
  const top = isMet(layer, index, row - 3) ? 0 : TILE;
  const x = (layer.first + index + Math.min(across, 0)) * TILE;
  const y = (row + 1) * HALF - SPAN + top;
  const sx = (INNER.length + order) * SPAN;

  context.drawImage(look.corner.image, sx, top, SPAN, SPAN - top, x, y, SPAN, SPAN - top);
}

function drawInnersAt(context, place) {
  INNER.forEach((way, face) => {
    if (isInner(place.layer, place, way)) {
      drawInner(context, place, face);
    }
  });
}

function drawLowersAt(context, place) {
  const { layer, index, row } = place;
  if (!isOpen(layer, index, row + 1)) {
    return;
  }

  const { pieces } = cellAt(layer, index, row);
  LOWER.forEach(({ piece, across, side }, order) => {
    const goesOn = isMet(layer, index + across, row) && isOpen(layer, index + across, row + 1);
    if (pieces[side] === piece && goesOn) {
      drawLower(context, place, order);
    }
  });
}

// whole painted stones over each corner of a kit that has them (`corners`)
export function drawCorners(context, { layer, looks }) {
  for (let index = 1; index < layer.columns - 1; index++) {
    const look = looks[layer.looks[index]];
    for (let row = 0; look?.corner && row < layer.rows; row++) {
      const draw = isOpen(layer, index, row) ? drawInnersAt : drawLowersAt;
      draw(context, { layer, look, index, row });
    }
  }
}
