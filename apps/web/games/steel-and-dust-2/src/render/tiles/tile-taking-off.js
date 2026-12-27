import { forgetOldRun, headHome, sinceLeft, watchFor } from './tile-startling.js';

// `after`: how long it takes to start once somebody is near, so that a flock is no row of twins;
// `way`: -1 or 1 for one that always leaves to the left or to the right, and not away from them
const FLIGHT = {
  near: 70,
  after: 0,
  way: null,
  speed: 2.1,
  rise: 1.2,
  ticks: 200,
  rests: 1,
  restPeriod: 40,
  wings: 2,
  turns: true,
};
// a bird gathers pace over this many ticks after it leaves the ground
const GATHER = 24;
const FADE = 20;

// its frames in turn: it sits on the first `rests`, plays the leap once, then beats its last
// `wings` for as long as it is seen
export function flightFrame({ frames, period, rests, restPeriod, wings }, { tick, since }) {
  if (since === null) {
    return Math.floor(tick / restPeriod) % rests;
  }

  const step = Math.floor(since / period);
  const leap = frames - rests - wings;

  return step < leap ? rests + step : rests + leap + ((step - leap) % wings);
}

// how far it has flown: off the ground only once its leap has played, slowly at first
export function flightPath({ speed, rise }, airborne) {
  const time = Math.max(0, airborne);
  const eased = time < GATHER ? (time * time) / (2 * GATHER) : time - GATHER / 2;

  return { across: Math.round(speed * eased), up: Math.round(rise * eased) };
}

// one with a `ceiling`, a row, climbs no higher than that and goes on level
const rowOf = (top, up, { ceiling = -Infinity }) => Math.max(top - up, Math.min(top, ceiling));

function flightOf(art) {
  return { ...FLIGHT, ...(art.bolts === true ? {} : art.bolts), period: art.period ?? 6 };
}

const strengthAt = (left) => Math.max(0, Math.min(1, left / FADE));

function drawTurned(context, image, { x, y, isTurned }) {
  if (!isTurned) {
    context.drawImage(image, x, y);

    return;
  }

  context.save();
  context.translate(x * 2 + image.width, 0);
  context.scale(-1, 1);
  context.drawImage(image, x, y);
  context.restore();
}

// a bird about the road (`bolts` on a piece with `frames`) sits till a hero (or a giant) comes near, then takes
// off away from them, up and out of the picture, and is not seen there again this run (unless it
// `comesBack`); its frames are painted facing right, and turned round for one that goes to the left, unless
// it stays where it is and only stirs (`turns: false`)
export function drawTakingOff(context, { piece, look }) {
  const { art, left, top } = piece;
  const flight = flightOf(art);
  forgetOldRun(piece, look);
  headHome(piece, look, flight);
  watchFor(piece, look, flight);

  const since = sinceLeft(piece, look, flight);
  if (since !== null && since >= flight.ticks) {
    return;
  }

  const index = flightFrame({ ...flight, frames: art.frames.length }, { tick: look.tick, since });
  const frame = art.frames[index];
  if (!frame?.ready) {
    return;
  }

  const leap = (art.frames.length - flight.rests - flight.wings) * flight.period;
  const { across, up } = flightPath(flight, since === null ? 0 : since - leap);
  const isTurned = flight.turns && (piece.away === -1) !== Boolean(piece.homeAt);
  const x = left + (piece.away ?? 1) * across;
  const place = { x, y: rowOf(top, up, flight), isTurned };
  const seenFor = piece.homeAt ? flight.comesBack : flight.ticks;
  context.globalAlpha = since === null ? 1 : strengthAt(seenFor - since);
  drawTurned(context, frame.image, place);
  context.globalAlpha = 1;
}
