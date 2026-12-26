const FLIGHT = {
  near: 70,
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

const isHero = (fighter) => fighter.side === 'player';
const isStoneAgain = (fighter) => fighter.yielding?.phase === 'rest';
// a giant who comes up out of the water beside a bird is as good a reason to leave
const startles = (fighter) =>
  isHero(fighter) || Boolean(fighter.def?.wades && !isStoneAgain(fighter));

// a run starts with heroes of its own, and with its birds back where they stood
function forgetOldRun(piece, look) {
  if (piece.startledBy && !look.fighters.includes(piece.startledBy)) {
    settle(piece);
  }
}

const settle = (piece) =>
  Object.assign(piece, { startledBy: null, leftAt: null, away: null, homeAt: null });

const middleOf = ({ left, art }) => left + art.image.width / 2;

const startlerNear = (piece, look, near) =>
  look.fighters.find(
    (fighter) => startles(fighter) && Math.abs(fighter.x - middleOf(piece)) < near,
  );

// one that `comesBack` flies home the way it left, over so many ticks, once the giant who startled it
// is stone again and nobody stands where it stood
function headHome(piece, look, { ticks, near, comesBack }) {
  const isGone = piece.startledBy && look.tick - piece.leftAt >= ticks;
  if (!comesBack || !isGone) {
    return;
  }

  if (!piece.homeAt && look.fighters.some(isStoneAgain) && !startlerNear(piece, look, near)) {
    piece.homeAt = look.tick + comesBack;
  }

  if (piece.homeAt && look.tick >= piece.homeAt) {
    settle(piece);
  }
}

// ticks it has been away from its perch, counted down again on its way home
function sinceLeft(piece, look) {
  if (!piece.startledBy) {
    return null;
  }

  return piece.homeAt ? piece.homeAt - look.tick : look.tick - piece.leftAt;
}

// what it keeps is a hero, who is there as long as the run is, even where a giant startled it
function watchFor(piece, look, near) {
  const close = startlerNear(piece, look, near);
  if (close && !piece.startledBy) {
    const away = middleOf(piece) < close.x ? -1 : 1;
    const startledBy = look.fighters.find(isHero) ?? close;
    Object.assign(piece, { startledBy, leftAt: look.tick, away });
  }
}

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
  watchFor(piece, look, flight.near);

  const since = sinceLeft(piece, look);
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
