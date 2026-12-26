import { VIEW_HEIGHT } from '../../../config.js';
import { isDry } from '../../../data/missions/basins.js';
import { surfaceAt } from '../../../data/missions/floods.js';
import { fallSlices } from '../ambient/falling-water.js';
import { CLEAR_LINES, clearFrame } from './clear-art.js';
import { bedAt } from './clear-beds.js';

const SPEED = 1.6;
// looked for this far past the wall's edge, and no fall lower than this is drawn
const PAST = 3;
const LEAST = 4;
const FOOT = VIEW_HEIGHT + 8;
// the last of the water before its lip thins out over this many steps of so many px
const TAPER = { steps: 3, wide: 2 };
// the froth's mound begins this far into its picture: what lies before it would lie on the dry wall
const MOUND = 10;

// where a basin's water runs out over lower water or bare ground: at its end `x`, `side` the way it
// falls, down to the row `foot`; null where a wall holds it
function fallAt({ terrain, hollows }, basin, side) {
  const x = side < 0 ? basin.from : basin.to;
  const beyond = side < 0 ? x - PAST : x + PAST - 1;
  const row = Math.round(basin.level);
  const bed = bedAt({ terrain, hollows }, beyond, row);
  if (bed === null) {
    return null;
  }

  const foot = Math.min(bed, surfaceAt(terrain, beyond) ?? Infinity, FOOT);

  return foot - row >= LEAST ? { x, side, row, foot } : null;
}

export function fallsOf(basin, { terrain, mission }) {
  if (basin.falls === false || isDry(basin)) {
    return [];
  }

  const hollows = mission.zones[basin.zone].tiles?.hollows ?? [];

  return [-1, 1].map((side) => fallAt({ terrain, hollows }, basin, side)).filter(Boolean);
}

// the run of a water behind the road, its last few px thinner and thinner toward an end it falls
// from, so its face never ends on an upright edge
export function taperedRuns(run, falls) {
  const reach = TAPER.steps * TAPER.wide;
  const ends = falls.map(({ side }) => side);
  const [from, to] = [
    run.from + (ends.includes(-1) ? reach : 0),
    run.to - (ends.includes(1) ? reach : 0),
  ];
  const steps = Array.from({ length: TAPER.steps }, (_, i) => i).flatMap((i) => {
    const lift = Math.round((run.lift * (i + 1)) / (TAPER.steps + 1));
    const [near, far] = [i * TAPER.wide, (i + 1) * TAPER.wide];

    return [
      ...(ends.includes(-1) ? [{ ...run, from: run.from + near, to: run.from + far, lift }] : []),
      ...(ends.includes(1) ? [{ ...run, from: run.to - far, to: run.to - near, lift }] : []),
    ];
  });

  return [{ ...run, from, to }, ...steps].filter((one) => one.to > one.from);
}

// a wall's drawn edge is notched: under its line a basin goes this far on behind it, or the water
// behind the wall would show there in another color
const RIM = 5;

export function rimsOf(run, falls) {
  const { flood } = run;
  const isWalled = (side) => !falls.some((fall) => fall.side === side);

  return [
    ...(run.from === flood.from && isWalled(-1)
      ? [{ from: run.from - RIM, to: run.from, side: -1 }]
      : []),
    ...(run.to === flood.to && isWalled(1) ? [{ from: run.to, to: run.to + RIM, side: 1 }] : []),
  ].map((span) => ({ ...run, ...span }));
}

function stamp(context, frame, { side, x, y }) {
  const image = side < 0 ? frame.turned : frame.image;
  context.drawImage(image, x, y);
}

function drawStream(context, piece, { x, side, row, foot }, tick) {
  const { width, height } = piece.image;
  const left = side < 0 ? x - width : x;
  const image = side < 0 ? piece.turned : piece.image;
  const run = Math.floor(tick * SPEED);
  for (const { y, sourceY, rows } of fallSlices({ top: row, foot, height, run })) {
    context.drawImage(image, 0, sourceY, width, rows, left, y, width, rows);
  }
}

function drawFroth(context, foam, { x, side, foot }) {
  const { width, height } = foam.image;
  const wide = width - MOUND;
  const image = side < 0 ? foam.turned : foam.image;
  const [from, left] = side < 0 ? [0, x + 1 - wide] : [MOUND, x - 1];
  const top = foot - CLEAR_LINES['weir-foam'];
  context.drawImage(image, from, 0, wide, height, left, top, wide, height);
}

export function drawFalls(context, falls, { art, tick }) {
  const stream = clearFrame(art, 'weir');
  const lip = clearFrame(art, 'weir-lip', { tick });
  const foam = clearFrame(art, 'weir-foam', { tick });
  if (!stream || !lip || !foam) {
    return;
  }

  for (const fall of falls) {
    drawStream(context, stream, fall, tick);

    const { x, side, row } = fall;
    const inside = lip.image.width - stream.image.width;
    const lipX = side < 0 ? x - stream.image.width : x - inside;
    stamp(context, lip, { side, x: lipX, y: row - CLEAR_LINES['weir-lip'] });
    drawFroth(context, foam, fall);
  }
}
