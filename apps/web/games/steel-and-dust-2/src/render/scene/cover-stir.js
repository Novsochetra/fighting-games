const BEHIND_TICKS = 8;
const FLY_TICKS = 36;
const FLY_SPEED = 1.4;
const FLY_LIFT = 3.2;
const FLY_FALL = 0.14;
const FADE_TICKS = 10;

function placed(piece, { x, y }) {
  const { width, height } = piece.image;

  return { left: Math.round(x - width / 2), top: Math.round(y - height + (piece.sink ?? 0)) };
}

export function drawPiece(context, piece, at, alpha = 1) {
  if (!piece?.ready) {
    return;
  }

  const { left, top } = placed(piece, at);
  context.globalAlpha = alpha;
  context.drawImage(piece.image, left, top);
  context.globalAlpha = 1;
}

export const shakeOffset = (ready) => (Math.floor(ready / 2) % 2 ? 1 : -1);

export function flight({ x, top, side }, age) {
  return {
    x: x - side * age * FLY_SPEED,
    y: top - age * FLY_LIFT + FLY_FALL * age * age,
    alpha: Math.min(1, (FLY_TICKS - age) / FADE_TICKS),
  };
}

// one laid in `front` is drawn here at rest too, so it stays before a deck's legs as it shakes
function drawShake(context, { cover, laid, piece }) {
  const ready = cover.hider?.ready ?? 0;
  if (ready > 0 || laid.front) {
    drawPiece(context, piece, { x: cover.x + (ready > 0 ? shakeOffset(ready) : 0), y: cover.y });
  }
}

function drawSprung(context, { cover, sprung, tiles, tick }) {
  const { leapt } = cover;
  const loose = leapt && sprung && tiles.dress[sprung];
  const age = leapt ? tick - leapt.tick : Infinity;
  if (!loose || age >= FLY_TICKS) {
    return;
  }

  const at = flight({ x: cover.x, top: cover.y - cover.height / 2, side: leapt.side }, age);
  drawPiece(context, loose, { x: at.x, y: at.y + loose.image.height / 2 }, at.alpha);
}

const stirring = (game, mission) =>
  (game.covers ?? [])
    .map((cover, index) => ({ cover, laid: mission.covers?.[index] }))
    .filter(({ laid }) => laid?.stir);

export function drawCoverStir(painter, { game, tiles, mission }) {
  for (const { cover, laid } of stirring(game, mission)) {
    drawShake(painter.context, { cover, laid, piece: tiles?.dress[laid.piece] });
    if (tiles) {
      drawSprung(painter.context, { cover, sprung: laid.sprung, tiles, tick: game.tickCount });
    }
  }
}

const sprungPiece = (piece) =>
  piece?.wakes === 'sprung' && piece.awake?.ready
    ? { ready: true, image: piece.awake.image, sink: piece.sink }
    : piece;

// in front of the fighters: the cover over its raider for his first ticks out, so he rises from
// behind it; whether any was drawn, so the heroes can be drawn over it again
export function drawCoversOver(painter, { game, tiles, mission }) {
  let drawn = false;
  for (const { cover, laid } of stirring(game, mission)) {
    const early = !cover.crest && cover.leapt && game.tickCount - cover.leapt.tick < BEHIND_TICKS;
    if (early && cover.leaper) {
      drawPiece(painter.context, sprungPiece(tiles?.dress[laid.piece]), { x: cover.x, y: cover.y });
      drawn = true;
    }
  }

  return drawn;
}
