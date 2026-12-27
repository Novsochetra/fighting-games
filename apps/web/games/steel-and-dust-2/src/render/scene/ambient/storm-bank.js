// how far into a frame of its strip a bank's face stands
const FACE = 80;
export const BANK_FRAMES = 8;
const ROLLS_TICKS = 10;
// the frames a bank goes in once its wind is let go (its picture's name with `-blown`), and how far out past the screen's
// side it is carried meanwhile
export const BLOWN_FRAMES = 12;
const CARRIED = 64;

function rolling(tick) {
  return { frames: BANK_FRAMES, frame: Math.floor(tick / ROLLS_TICKS) % BANK_FRAMES, away: 0 };
}

function blown(gone) {
  const frame = Math.min(BLOWN_FRAMES - 1, Math.floor(gone * BLOWN_FRAMES));

  return { frames: BLOWN_FRAMES, frame, away: Math.round(gone * gone * CARRIED) };
}

// a storm's front coming in from the right, its face at `front` (`bank`, the picture's name). One that is let go
// (`gone`, 0 to 1) parts billow by billow as the wind carries it out
export function drawStormBank(painter, { sprites, front, tick, bank, gone = 0 }) {
  const piece = sprites?.[gone ? `${bank}-blown` : bank];
  if (!piece?.ready) {
    return;
  }

  const { frames, frame, away } = gone ? blown(gone) : rolling(tick);
  const { width, height } = piece.image;
  const wide = width / frames;
  const x = front - FACE + away;

  const { context } = painter;
  context.save();
  context.globalAlpha = 1;
  context.globalCompositeOperation = 'source-over';
  context.drawImage(piece.image, frame * wide, 0, wide, height, x, 0, wide, height);
  context.restore();
}
