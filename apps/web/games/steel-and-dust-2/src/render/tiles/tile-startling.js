const isHero = (fighter) => fighter.side === 'player';
const isStoneAgain = (fighter) => fighter.yielding?.phase === 'rest';
// a giant who comes up out of the water beside a bird is as good a reason to leave
const startles = (fighter) =>
  isHero(fighter) || Boolean(fighter.def?.wades && !isStoneAgain(fighter));

const settle = (piece) =>
  Object.assign(piece, { startledBy: null, leftAt: null, away: null, homeAt: null });

// a run starts with heroes of its own, and with its birds back where they stood
export function forgetOldRun(piece, look) {
  if (piece.startledBy && !look.fighters.includes(piece.startledBy)) {
    settle(piece);
  }
}

const middleOf = ({ left, art }) => left + art.image.width / 2;

const startlerNear = (piece, look, near) =>
  look.fighters.find(
    (fighter) => startles(fighter) && Math.abs(fighter.x - middleOf(piece)) < near,
  );

const GATE_HALF = 48;

// a bird on a gate (`perch: 'fence'`) goes at the first blow on it, before it comes down under the bird
const struckUnder = (piece, look, perch) =>
  perch === 'fence' &&
  look.fences?.find(({ x, hits }) => hits > 0 && Math.abs(x - middleOf(piece)) < GATE_HALF);

// one that `comesBack` flies home the way it left, over so many ticks, once the giant who startled it
// is stone again and nobody stands where it stood
export function headHome(piece, look, { after, ticks, near, comesBack }) {
  const isGone = piece.startledBy && look.tick - piece.leftAt >= after + ticks;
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

// ticks it has been away from its perch, counted down again on its way home; none while it sits or is
// about to go
export function sinceLeft(piece, look, { after }) {
  if (!piece.startledBy) {
    return null;
  }

  if (piece.homeAt) {
    return piece.homeAt - look.tick;
  }

  const since = look.tick - piece.leftAt - after;

  return since < 0 ? null : since;
}

// what it keeps is a hero, who is there as long as the run is, even where a giant startled it, or a gust of wind one that
// leaves before it (`gusts`)
export function watchFor(piece, look, { near, way, perch, gusts }) {
  const blown = gusts && look.gusting ? look.fighters.find(isHero) : null;
  const close = startlerNear(piece, look, near) || struckUnder(piece, look, perch) || blown;
  if (close && !piece.startledBy) {
    const away = way ?? (middleOf(piece) < close.x ? -1 : 1);
    const startledBy = look.fighters.find(isHero) ?? close;
    Object.assign(piece, { startledBy, leftAt: look.tick, away });
  }
}
