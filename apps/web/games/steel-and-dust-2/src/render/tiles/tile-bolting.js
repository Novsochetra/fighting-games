const NEAR = 60;
const SPEED = 3;
const GONE = 40;

// a creature set about the road (`bolts`, a monkey) runs off the first time a fighter on the
// hero's side comes near, away from them and out of sight, and is not seen there again; the
// moment it bolted is kept on the piece, as the picture of the road is kept
export function drawBolting(context, { piece, look }) {
  const { art, left, top } = piece;
  const middle = left + art.image.width / 2;
  const hero = look.fighters.find(
    (fighter) => fighter.side === 'player' && Math.abs(fighter.x - middle) < NEAR,
  );
  if (hero && piece.boltedAt === undefined) {
    Object.assign(piece, { boltedAt: look.tick, away: middle < hero.x ? -1 : 1 });
  }

  const since = piece.boltedAt === undefined ? 0 : look.tick - piece.boltedAt;
  if (since > GONE || since < 0) {
    return;
  }

  const hop = since > 0 ? -Math.round(Math.abs(Math.sin(since / 3)) * 4) : 0;

  context.save();
  context.globalAlpha = 1 - since / GONE;
  context.drawImage(art.image, left + (piece.away ?? 0) * since * SPEED, top + hop);
  context.restore();
}
