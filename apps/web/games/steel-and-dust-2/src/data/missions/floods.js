import { GROUND_Y, VIEW_HEIGHT } from '../../config.js';
import { findLast } from '../../lib/lists.js';
import { smoothstep } from '../../lib/math.js';
import { pickSet } from '../../lib/objects.js';
import { FLOOD } from '../flood.js';
import { layoutBasins } from './basins-layout.js';
import { CRESTS, fallenAt, inFalls } from './flood-falls.js';

const rowOf = (rise) => GROUND_Y - rise;
// a water a zone has none of beside it runs down out of sight
const OUT_OF_SIGHT = VIEW_HEIGHT + 12;

// what rides on a zone's water and where it runs: `floats`, [offset, piece of dressing, how it lies],
// `sink` rows under the line and bobbing `bob`; and `rushes`, [from, to, 'left' or 'right'], where it
// races along
function layoutLook({ floats = [], rushes = [] }, left) {
  return {
    floats: floats.map(([offset, piece, { sink = 1, bob = 0 } = {}]) => ({
      x: left + offset,
      piece,
      sink,
      bob,
    })),
    rushes: rushes.map(([from, to, side]) => ({
      from: left + from,
      to: left + to,
      rightward: side === 'right',
    })),
  };
}

// what a clear water keeps just as its zone says it: whose pictures it is laid from (`look`), the light
// on it (`glints`), how dark it is under a roof (`shade`, 0 to 1), what lies and swims under it
// (`drowned`), that it meets the road before it in a step, not a slope (`still`), and that the colour of
// the water before it goes over into its own (`eases`)
const KEPT = ['look', 'glints', 'shade', 'drowned', 'still', 'eases'];

const wallAt = (until, left) => (until === undefined ? {} : { until: left + until });

// a zone's `flood`, in rises over the road like its `ground`: `levels`, where the water lies as the
// zone starts and after each of its waves; `floors`, the floor each wave is fought on where it is
// not the ground at the wave's own place; `past`, [offset, rise] places on the way that call the
// water up; `turned`, where a boss below half health raises it to; and `behind`, where the water
// that shows over the road, at its back, comes up to a boss who wades there; and `until`, the offset of
// the wall it stops at, where the road goes on over open air. Its `basins` are waters of
// their own between two walls (basins-layout.js), which a zone may have without any `levels`
export function layoutFlood({ levels, floors = null, past = [], ...rows }, left) {
  const { turned = null, behind = null, until, basins, ...look } = rows;

  return {
    ...(basins && { basins: layoutBasins(basins, left) }),
    ...pickSet(look, KEPT),
    ...wallAt(until, left),
    levels: levels && levels.map(rowOf),
    floors: floors && floors.map(rowOf),
    past: past.map(([offset, rise]) => ({ at: left + offset, row: rowOf(rise) })),
    turned: turned === null ? null : rowOf(turned),
    behind: behind === null ? null : rowOf(behind),
    ...layoutLook(look, left),
  };
}

// a road without a flood has no `floods` at all; a basin comes after its zone's own water there
export function floodAt({ floods }, x) {
  return (floods && findLast(floods, (flood) => x >= flood.from && x < flood.to)) ?? null;
}

const waterOf = (floods, zone, edge) =>
  findLast(floods, (flood) => flood.zone === zone && edge >= flood.from && edge <= flood.to) ??
  null;

const joinReach = (first, second) =>
  Math.min(FLOOD.joinMost, Math.abs(first - second) * FLOOD.joinRun);

// a flood's own share of the way to the next one's level, `along` its way there: from the higher water
// down to the lower in falls, or a slope where there is little between them
function shareOf({ level, beyond }, along) {
  if (!beyond || !inFalls(level, beyond.level)) {
    return smoothstep(along);
  }

  return level < beyond.level ? fallenAt(along) : 1 - fallenAt(1 - along);
}

// what a flood runs into at x and how far into it the spot is, 0 to 1: half way at the edge of the
// two; one with no water beside it runs down out of sight by its own edge. Null where it lies level
export function joinAt(floods, flood, x) {
  const near = x - flood.from < flood.to - x ? 'before' : 'after';
  if (!flood.joined[near]) {
    return null;
  }

  const [edge, side] = near === 'before' ? [flood.from, -1] : [flood.to, 1];
  const beyond = waterOf(floods, flood.zone + side, edge);
  const level = beyond?.level ?? OUT_OF_SIGHT;
  const reach = joinReach(flood.level, level);
  const away = Math.abs(x - edge);
  if (away >= reach) {
    return null;
  }

  const along = (1 - away / reach) * (beyond ? 0.5 : 1);

  return { beyond, level, along, share: shareOf({ level: flood.level, beyond }, along) };
}

// where the waves stand that a water runs down over to the next one's: each one's place, the row of its
// crest and the way the water goes; none where it does not go down in falls
export function standingWaves(floods, flood) {
  const next = flood.joined.after && waterOf(floods, flood.zone + 1, flood.to);
  if (!next || !inFalls(flood.level, next.level)) {
    return [];
  }

  const reach = joinReach(flood.level, next.level);
  const rightward = flood.level < next.level;
  const [top, foot] = rightward ? [flood.level, next.level] : [next.level, flood.level];
  const way = rightward ? 1 : -1;

  return CRESTS.map((along) => ({
    x: Math.round(flood.to + way * (along * 2 - 1) * reach),
    row: Math.round(top + (foot - top) * fallenAt(along)),
    rightward,
  }));
}

// the water's row at x: level, but where two zones meet on the road it runs down from the higher
// to the lower, so neither ends on an upright edge
export function levelAt(floods, flood, x) {
  const join = joinAt(floods, flood, x);

  return join ? flood.level + (join.level - flood.level) * join.share : flood.level;
}

// the row the water's surface is drawn on, and stood in, at x; null where there is no flood
export function surfaceAt(terrain, x) {
  const flood = floodAt(terrain, x);

  return flood && Math.round(levelAt(terrain.floods, flood, x));
}

export function depthAt(terrain, x, y) {
  const row = terrain.floods ? surfaceAt(terrain, x) : null;

  return row === null ? 0 : Math.max(0, y - row);
}

// the row the water at the road's back comes up to a body in it; null where none shows there
export const waterBehind = (terrain, x) => floodAt(terrain, x)?.behind ?? null;

export const isDeep = (terrain, x, y) => depthAt(terrain, x, y) > FLOOD.wade;
