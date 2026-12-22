const isHero = (fighter) => fighter.side === 'player';

// when the hero that sets it off came under it, kept on the piece, as the picture of the road is; a
// run starts with heroes of its own, and with the creature back where it sat
function startledAt(piece, look, near) {
  if (piece.startledBy && !look.fighters.includes(piece.startledBy)) {
    Object.assign(piece, { startledBy: null, leftAt: null });
  }

  const middle = piece.left + piece.art.image.width / 2;
  const hero = look.fighters.find(
    (fighter) => isHero(fighter) && Math.abs(fighter.x - middle) < near,
  );
  if (hero && !piece.startledBy) {
    Object.assign(piece, { startledBy: hero, leftAt: look.tick });
  }

  return piece.leftAt ?? null;
}

export function dartedUp({ after, spurts }, since) {
  let left = since - after;
  let up = 0;
  for (const { rise, ticks, rest } of spurts) {
    if (left <= 0) {
      break;
    }

    up += Math.round(rise * Math.min(1, left / ticks));
    left -= ticks + rest;
  }

  return up;
}

// a lizard on a wall (`darts`) that something is about to come off: it sits till a hero sets that
// going, then runs up out of its way
export function dartOf(piece, look) {
  const { darts } = piece.art;
  if (!darts) {
    return 0;
  }

  const leftAt = startledAt(piece, look, darts.near);

  return leftAt === null ? 0 : dartedUp(darts, look.tick - leftAt);
}
