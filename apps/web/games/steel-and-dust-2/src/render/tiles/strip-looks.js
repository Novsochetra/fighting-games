import { GROUND_Y } from '../../config.js';
import { AUTO_CELLS } from './auto-cells.js';
import { stretchShading } from './stretch-shading.js';
import { TILE } from './tile-cells.js';

const pictureOf = (piece) =>
  piece?.ready
    ? { image: piece.image, width: piece.image.width, height: piece.image.height }
    : null;

// a fill that failed to load leaves the kit's own fill cells to be laid in its place
const fillCells = ({ atlas }) => ({
  image: atlas,
  sy: AUTO_CELLS.c[0] * TILE,
  width: AUTO_CELLS.c[2] * TILE,
  height: TILE,
});

// a back wall a fight is seen against may be laid in a paler tone of its own (`backTone`, named in
// the road's `kitShades` too), as what is farther off is paler and flatter, or in the kit's shade
const wallShading = (shading, { kits }) => ({
  ...shading,
  backColor: kits?.[shading.backTone] ?? shading.color,
});

// how a kit's tops look from a row down (`from`), when it has a look of their own for them
function lowLook({ low, shading }, look) {
  const atlas = pictureOf(low?.atlas);

  return atlas
    ? { ...look, atlas: atlas.image, tops: pictureOf(low.tops), from: GROUND_Y - shading.low }
    : null;
}

function lookOf(kit, shade) {
  const look = {
    atlas: kit.atlas,
    fill: pictureOf(kit.fill) ?? fillCells(kit),
    fringe: pictureOf(kit.fringe),
    ends: pictureOf(kit.ends),
    corner: pictureOf(kit.corner),
    tops: pictureOf(kit.tops),
    shading: wallShading(stretchShading(kit.shading, shade), shade),
  };

  return { ...look, low: lowLook(kit, look) };
}

// what a strip zone's ground is laid from, numbered as its grid's `looks` are: the zone's own kit
// 1, its materials 2 and on; a kit worn twice is one look, so it joins itself without a seam
export function stripLooks(kits, shade) {
  const made = new Map(kits.map((kit) => [kit, lookOf(kit, shade)]));

  return [null, ...kits.map((kit) => made.get(kit))];
}
