import { VIEW_HEIGHT } from '../../config.js';
import { trait } from '../scene/ambient/motion.js';

// how far under and over the screen a bat still is on its way
const MARGIN = 40;
const TURNS = 97;
const BEATS = 6;
const BEAT_TICKS = 3;

// where the `i`th bat of a flight is, `elapsed` ticks after the first of them came: each climbs the
// screen at a pace of its own, weaving, and comes again from below until the flight is over
// (`until`); null while it is not there. What it does by hash and tick alone replays the same
export function climbingBat(i, elapsed, { paces: [slow, fast], until, rush }) {
  const pace = slow + trait(i, 1) * (fast - slow);
  const life = (VIEW_HEIGHT + MARGIN * 2) / pace;
  const since = elapsed - trait(i, 0) * rush;
  const turn = Math.floor(since / life);
  if (since < 0 || elapsed - since + turn * life > until) {
    return null;
  }

  const seed = i * TURNS + turn;
  const age = since - turn * life;
  const beat = 11 + trait(seed, 3) * 9;

  return {
    seed,
    lane: trait(seed, 2) * 2 - 1,
    weave: Math.sin(age / beat + trait(seed, 4) * 6.3),
    lean: Math.cos(age / beat + trait(seed, 4) * 6.3),
    y: Math.round(VIEW_HEIGHT + MARGIN - pace * age),
  };
}

// one cell of a sheet laid with its middle on a spot; every bat is painted flying to the left
export function drawBat(context, sheet, { column, row, x, y, flip }) {
  const { image, cell } = sheet;
  const left = Math.round(x - cell / 2);
  const top = Math.round(y - cell / 2);
  const from = [column * cell, row * cell, cell, cell];
  if (!flip) {
    context.drawImage(image, ...from, left, top, cell, cell);

    return;
  }

  context.save();
  context.translate(left * 2 + cell, 0);
  context.scale(-1, 1);
  context.drawImage(image, ...from, left, top, cell, cell);
  context.restore();
}

// a sheet of square cells among the road's effects, or null while it is not there yet
export function batSheet(scene, name, cell) {
  const piece = scene.backdrop.zoneScenes?.fx?.[name];

  return piece?.ready ? { image: piece.image, cell } : null;
}

// inside the hill a bat keeps to the way up; once over the rim they draw apart, each its own way
const spreadOver = ({ seed, lane, y }, rim) =>
  Math.max(0, rim - y) * lane * (0.5 + trait(seed, 5) * 1.1);

// a flight of them: how many (`count`), the sheet's rows they are of (`rows`), how far either side of
// the way's middle they keep (`wide`) and how far they weave
export function drawFlight(context, sheet, { flight, rise }) {
  if (!sheet || rise.elapsed < 0) {
    return;
  }

  for (let i = 0; i < flight.count; i++) {
    const bat = climbingBat(i, rise.elapsed, { ...flight, until: rise.until });
    if (!bat) {
      continue;
    }

    const x = rise.middle + bat.lane * flight.wide + bat.weave * flight.weave;
    const [first, last] = flight.rows;
    drawBat(context, sheet, {
      column: Math.floor(rise.elapsed / BEAT_TICKS + i * 5) % BEATS,
      row: first + Math.floor(trait(bat.seed, 6) * (last - first + 1)),
      x: x + spreadOver(bat, rise.rim),
      y: bat.y,
      flip: bat.lean * flight.weave + bat.lane * 4 > 0,
    });
  }
}
