import { VIEW_HEIGHT } from '../../../config.js';
import { onScreen } from './flood-runs.js';
import { drawFall, drawStanding, drawTorrents } from './flood-rush.js';
import { STRIPS, layStrip } from './water-sheet.js';

// the water carries on this far under the screen, as a ride shows a zone's ground below its foot
const DEPTH = VIEW_HEIGHT * 3;
// the far water: how far over the level it lies, how it follows the road, and how it slides
const BACK = { name: 'back', lift: 16, parallax: 0.45, pace: 0.04, period: 19 };

// how a strip lies: `pace`, px a tick it slides; `near`, px it slides against the road for each the
// camera goes, as what lies nearer the viewer does; `period`, ticks to a frame; `over`, its rows
// over the line; `level`, only where the water lies level; `own`, a look's alone, so it goes as the
// look does. No two slide alike, so the water never comes round to where it was
const BEHIND = [
  { name: 'behind', pace: 0.05 },
  { name: 'crest', over: 3, pace: 0.09, period: 17 },
];
const BODY = [
  { name: 'body', pace: -0.05 },
  { name: 'plume', pace: -0.12, near: 0.03 },
];
const SURFACE = [
  { name: 'silk', rows: 9, pace: -0.09, period: 11, level: true },
  { name: 'silk', skip: 9, rows: 13, pace: -0.15, near: 0.04, period: 11 },
  { name: 'silk', skip: 22, pace: -0.22, near: 0.1, period: 11 },
  { name: 'glints', pace: -0.03, period: 16, level: true, own: true },
  { name: 'things', pace: -0.17, near: 0.05, level: true, own: true },
  { name: 'crest', over: 3, pace: -0.11, period: 15 },
  { name: 'wavelet', over: 3, pace: -0.4, level: true },
];

function layOne(context, { strip, from, to, row, image }, { tick, cameraX }) {
  const { name, pace, near = 0, period = 1, over = 0, skip = 0, rows } = strip;
  layStrip(context, image, {
    name,
    from,
    to,
    y: row - over + skip,
    skip,
    rows,
    time: tick / period,
    shift: Math.floor(tick * pace - cameraX * near),
  });
}

function layPieces(context, { strip, pieces, image, rowOf }, at) {
  for (const piece of pieces) {
    const { from, to, share, left, fall } = piece;
    const alpha = strip.own ? share * left : share;
    if (alpha > 0 && (!strip.level || fall === 0)) {
      context.globalAlpha = alpha;
      layOne(context, { strip, from, to, row: rowOf(piece), image }, at);
    }
  }
}

// each coat over the one before it: the same drawing in other colours, so one turns into the other
function layStrips(context, { strips, coats, rowOf }, at) {
  for (const { image, pieces, own } of coats) {
    for (const strip of strips) {
      layPieces(context, { strip, pieces: strip.own ? own : pieces, image, rowOf }, at);
    }
  }

  context.globalAlpha = 1;
}

// the silt under the strips, for a ride that shows what lies below the screen
function layDeep(painter, coats) {
  const rows = coats.flatMap(({ pieces }) => pieces.map(({ row }) => row));
  const top = Math.max(...rows) + STRIPS.body[1];
  for (const { deep, pieces } of coats) {
    for (const { from, to, share } of pieces) {
      painter.alpha(share).use(deep);
      painter.rect(from, top, to - from, DEPTH - top).alpha(1);
    }
  }
}

const onLine = ({ row }) => row;
const behindLine = ({ row, lift }) => row - lift;

// behind the road: seen in every gap, under every deck and between its posts
export function drawBehind(painter, coats, at) {
  layStrips(painter.context, { strips: BEHIND, coats, rowOf: behindLine }, at);
}

// before the road and the fighters: opaque but for a hand's breadth under the line, so whoever
// wades and whatever is drowned is made out there and then lost in the silt
export function drawBody(painter, coats, at) {
  if (coats.length) {
    layDeep(painter, coats);
    layStrips(painter.context, { strips: BODY, coats, rowOf: onLine }, at);
  }
}

// what plays on it, over what it mirrors; where it runs, the waves of `main`, the picture it wears
// most of
export function drawSurface(painter, { coats, runs }, { main, ...at }) {
  layStrips(painter.context, { strips: SURFACE, coats, rowOf: onLine }, at);
  for (const run of main ? runs : []) {
    drawFall(painter.context, run, { image: main.image, ...at });
    drawTorrents(painter.context, run, { image: main.image, ...at });
  }

  drawStanding(painter.context, runs, at);
}

// the far water over the feet of the near scenery, on the screen and not in the world
export function drawBack(painter, coats, { tick, cameraX }) {
  const { context } = painter;
  const shift = Math.floor(tick * BACK.pace) - Math.floor(cameraX * BACK.parallax);
  for (const { image, pieces } of coats) {
    for (const piece of pieces) {
      const place = { ...onScreen(piece, cameraX), y: behindLine(piece) - BACK.lift, shift };
      context.globalAlpha = piece.share;
      layStrip(context, image, { name: BACK.name, time: tick / BACK.period, ...place });
    }
  }

  context.globalAlpha = 1;
}
