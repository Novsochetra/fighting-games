import { TILE, cellOf, tileHash } from './tile-cells.js';

// a back wall of an autotiled stretch stands in the shade behind the ground, its kit's joints and
// rim calmed toward the kit's own dark (`backShade`, or this much): half way, so its joints keep
// half the contrast of the stone in front
const BACK_SHADE = 0.5;

// a broken end crumbles in from the wall's full width at its foot to this far in at its top, in
// rows of rubble a few pixels more or less each
const RUBBLE = 30;
const RUBBLE_ROW = 4;

const columnsOf = (back) => [Math.floor(back.from / TILE) * TILE, Math.ceil(back.to / TILE) * TILE];

// its top course wears the kit's own top, mat and coping, as the walls in front of it do
function layTopEdge(context, kit, back) {
  const [left, right] = columnsOf(back);
  for (let x = left; x < right; x += TILE) {
    const { sx, sy } = cellOf('top', tileHash(x, back.top));
    context.drawImage(kit, sx, sy, TILE, TILE / 2, x, back.top, TILE, TILE / 2);
  }
}

function calm(context, back, shading) {
  const [left, right] = columnsOf(back);
  context.globalAlpha = shading.backShade ?? BACK_SHADE;
  context.fillStyle = shading.color;
  context.fillRect(left, back.top, right - left, back.bottom - back.top);
  context.globalAlpha = 1;
}

// a wall cut off by the road (`broken`) ends in rubble at both ends, never in steps
export function breakIntoRubble(context, back) {
  if (!back.broken) {
    return;
  }

  const [left, right] = columnsOf(back);
  const height = back.bottom - back.top;

  context.save();
  context.globalCompositeOperation = 'destination-out';
  for (let y = back.top; y < back.bottom; y += RUBBLE_ROW) {
    const reach = Math.round(((back.bottom - y) / height) * RUBBLE);
    context.fillRect(left, y, reach + (tileHash(left, y) % 5), RUBBLE_ROW);

    const bite = reach + (tileHash(right, y) % 5);
    context.fillRect(right - bite, y, bite, RUBBLE_ROW);
  }

  context.restore();
}

export function finishAutoBack(context, kit, { back, shading }) {
  layTopEdge(context, kit, back);
  calm(context, back, shading);
  breakIntoRubble(context, back);
}
