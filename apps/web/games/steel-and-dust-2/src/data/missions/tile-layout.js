import { GROUND_Y } from '../../config.js';
import { coverDress } from './covers-layout.js';

// [from, to] from the zone's left wall, and the top and bottom as rises above the road
const rowsOf = (left, [from, to, topRise, bottomRise]) => ({
  from: left + from,
  to: left + to,
  top: GROUND_Y - topRise,
  bottom: GROUND_Y - bottomRise,
});

// a block of a zone's tile kit standing free of the ground: an overhang, a cornice or a ceiling
// (one whose top is above the screen); a `solid` one stops a rising head, and a `bare` one is not
// drawn, for a zone that dresses it in a picture of its own; nothing of a strip kit hangs under one whose underside is
// such a picture (`paintedUnder`)
function placeBlock(left, [from, to, topRise, bottomRise, options = {}]) {
  const { solid = false, bare = false, paintedUnder = false } = options;

  return {
    ...rowsOf(left, [from, to, topRise, bottomRise]),
    solid,
    ...(bare && { bare }),
    ...(paintedUnder && { paintedUnder }),
  };
}

// where the ground ends in the air (`hollows`: [from, to, underside's rise]): it is drawn down to
// that underside only, its fighters' floor as solid as ever; the ground closes again on the
// hollow's own `floor`, or under the screen, where a ride may show it. Nothing of a strip kit hangs
// under a `bare` one, which wears a picture of its own
const HOLLOW_FLOOR = -56;

const placeHollow = (left, [from, to, bottomRise, floorRise = HOLLOW_FLOOR, options = {}]) => ({
  from: left + from,
  to: left + to,
  bottom: GROUND_Y - bottomRise,
  floor: GROUND_Y - floorRise,
  ...(options.bare && { bare: true }),
});

// a back wall, with its own painting over its stones if it names one (`texture`), and a broken
// course along its top where it stands open to the sky (`cap`), and its end in the open broken stone
// by stone (`ragged`: 'left', 'right' or 'both')
function placeBack(left, [from, to, topRise, bottomRise, texture = null, options = {}]) {
  const { cap = false, broken = false, ragged = null } = options;

  return { ...rowsOf(left, [from, to, topRise, bottomRise]), texture, cap, broken, ragged };
}

// a dressing piece set by hand: on the ground under it, raised that many pixels over it (a
// number), on the highest surface there (`'top'`, a ledge), hanging from the lowest underside
// there, a hollow's among them (`'hang'`), or from the top of the screen (`'sky'`), or on the
// ground behind the other pieces (`'behind'`, in front of the back walls only); one set by a word
// may be lifted that many pixels more (`lift`), as the map tour's editor sets it
function placeDress(zone, [offset, name, where, lift = 0]) {
  const x = zone.left + offset;
  if (typeof where === 'number') {
    return { x, name, on: 'ground', raise: where, behind: false };
  }

  const on = where === 'behind' || where === undefined ? 'ground' : where;

  return { x, name, on, raise: lift, behind: where === 'behind' };
}

// a stretch of an autotiled zone laid in another kit's material (`materials`: [from, to, kit])
const placeMaterial = (left, [from, to, kit]) => ({ from: left + from, to: left + to, kit });

// a zone whose ground is laid from a tile kit (`tiles`, the kit's name) and the blocks, hollows,
// back walls and dressing it sets on it, its covers among them, in the world's own columns and rows
export function layoutZoneTiles(spec, zone) {
  return {
    kit: spec.tiles,
    materials: (spec.materials ?? []).map((material) => placeMaterial(zone.left, material)),
    blocks: (spec.blocks ?? []).map((block) => placeBlock(zone.left, block)),
    hollows: (spec.hollows ?? []).map((hollow) => placeHollow(zone.left, hollow)),
    backs: (spec.backs ?? []).map((back) => placeBack(zone.left, back)),
    dress: [...(spec.dress ?? []), ...coverDress(spec)].map((piece) => placeDress(zone, piece)),
  };
}

// the solid blocks a rising body's head meets
export function layoutCeilings(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.blocks ?? [])
      .map((block) => placeBlock(zones[index].left, block))
      .filter((block) => block.solid)
      .map(({ from, to, bottom }) => ({ from, to, bottom })),
  );
}
