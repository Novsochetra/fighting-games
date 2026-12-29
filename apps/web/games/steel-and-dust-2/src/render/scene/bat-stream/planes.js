import { VIEW_WIDTH } from '../../../config.js';

const BEATS = 6;

// ticks since the bats began to cross, before that below 0, and the tick their end was set for
export function streamClock({ phase, time, warn, lasts }) {
  if (phase === 'warn') {
    return { since: time - warn, end: lasts };
  }

  return { since: phase === 'clear' ? lasts + time : time, end: lasts };
}

// where along the stream its tail is laid on: the first clean cut of the body still out of sight
// as the tail sets out
function tailAt({ head, cut, speed, sets, lead }, end) {
  const past = speed * (end - lead - sets) - head;

  return head + Math.max(0, Math.ceil(past / cut)) * cut;
}

// the stream from its head to its tail as pieces of the sheet's row: `at` along the stream, `from` in
// the sheet, `width`
function pieceAt({ head, body, tail }, along, tailFrom) {
  if (along < head) {
    return { at: 0, from: 0, width: head };
  }

  if (along >= tailFrom) {
    return along < tailFrom + tail ? { at: tailFrom, from: head + body, width: tail } : null;
  }

  const at = head + Math.floor((along - head) / body) * body;

  return { at, from: head, width: Math.min(body, tailFrom - at) };
}

// what of a plane is in the picture: [{ from, width, x }], cut to its edges
export function planePieces(plane, { since, end }, view = VIEW_WIDTH) {
  const headX = Math.round(view - plane.speed * (since - plane.sets));
  const tailFrom = tailAt(plane, end);
  const pieces = [];
  let along = Math.max(0, -headX);
  while (along + headX < view) {
    const piece = pieceAt(plane, along, tailFrom);
    if (!piece) {
      break;
    }

    const width = Math.min(piece.at + piece.width - along, view - along - headX);
    pieces.push({ from: piece.from + along - piece.at, width, x: along + headX });
    along += width;
  }

  return pieces;
}

const sway = (tick, { rows }) => Math.round(Math.sin(tick * 0.035 + rows) * 3);

export function drawPlane(context, art, { name, clock, tick, x = 0 }) {
  const plane = art.spec.planes[name];
  const sheet = art.sheets[plane.sheet];
  if (!sheet.ready) {
    return;
  }

  const row = (Math.floor(tick / plane.beat) % BEATS) * plane.rows;
  const y = plane.top + sway(tick, plane);
  for (const piece of planePieces(plane, clock)) {
    const source = [piece.from, row, piece.width, plane.rows];
    context.drawImage(sheet.image, ...source, x + piece.x, y, piece.width, plane.rows);
  }
}
