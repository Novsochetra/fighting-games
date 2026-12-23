import { drawHalo, drawPainted } from '../fx/ghost-glow.js';
import { fallOf } from './ap-streak.js';

// the painted disc is this wide, and stands for her light while that is about as big. She is the lantern of
// the court: a wide soft light lies round it
const DISC = { name: 'heap-her-disc', wide: 46, alpha: 0.8 };
const ROUND = { wider: 26, alpha: 0.42 };
// in the second half of the fight it is a third bigger, and what is new of it is jade
const TURNED = { wider: 15, alpha: 0.7 };
// all that is left about her while her own light gutters, so she still parts from the stones
const FAINT = { under: 34, wide: 62, tall: 54, alpha: 0.5 };

// of all this light about her so much lies over what stands in the court as well, or that would go to one
// grey; the rest is laid on behind it (ap-on-stone.js)
export const OVER_COURT = 1 / 3;

// where it stands behind her: back along the way she comes down
export function behindOf({ x, y, facing, ai }, { back, streaks }) {
  const { across, down } = fallOf(streaks ? ai : null);

  return { x: x - facing * back * across, y: y - back * down };
}

// drawn out behind her it lies along her way too, and while that is steep the white in the middle of it is half as strong
function alongFall(painter, boss, { look, middle }, draw) {
  const { slope, steep } = fallOf(look.streaks ? boss.ai : null);
  if (!steep) {
    draw(1);
    return;
  }

  const { context } = painter;
  const lean = slope * boss.facing;
  context.save();
  context.transform(1, lean, 0, 1, 0, -lean * middle.x);
  draw(1 - steep / 2);
  context.restore();
}

function drawRound(painter, { x, y, share }, { wide, tall, alpha, warm, turned, body, round }) {
  if (round > 0) {
    const size = { wide: wide + ROUND.wider, tall: tall + ROUND.wider };
    drawHalo(painter, {
      x,
      y,
      ...size,
      alpha: ROUND.alpha * round * alpha * (1 - warm) * body * share,
    });
  }

  if (turned) {
    const size = { wide: wide + TURNED.wider, tall: tall + TURNED.wider };
    drawHalo(painter, { x, y, ...size, alpha: TURNED.alpha * turned * share, hue: 'turned' });
  }
}

export function drawVeil(painter, boss, { look, fx, share }) {
  const { x, y } = behindOf(boss, look);
  if (look.wide < FAINT.under && !look.streaks && !look.warm) {
    drawHalo(painter, { x, y, ...FAINT, alpha: FAINT.alpha * look.body * share });
  }

  drawRound(painter, { x, y, share }, look);

  const { wide, tall } = look;
  const alpha = look.alpha * (1 - look.warm) * share;
  const isWhole = [wide, tall].every((size) => Math.abs(size - DISC.wide) < 5);
  if (!isWhole || !drawPainted(painter, fx, DISC.name, { x, y, alpha: DISC.alpha * alpha })) {
    alongFall(painter, boss, { look, middle: { x, y } }, (part) =>
      drawHalo(painter, { x, y, wide, tall, alpha: alpha * part }),
    );
  }
}
