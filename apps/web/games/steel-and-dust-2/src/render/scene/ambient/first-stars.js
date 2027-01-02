const TWINKLES = 0.25;
const TWINKLE_RATE = 0.035;

const twinkle = (index, tick) =>
  1 - TWINKLES + TWINKLES * Math.sin(tick * TWINKLE_RATE + index * 2.1);

// single points of light that stand still in the sky, [x, y, how bright] on the screen, as far out as `power` says of
// the fight. The bright ones have four short rays
export function drawFirstStars(painter, { effect, tick, colors, game }) {
  const power = effect.power(game);
  if (power <= 0) {
    return;
  }

  painter.use(colors.stars);
  effect.stars.forEach(([x, y, bright], index) => {
    const alpha = power * bright * twinkle(index, tick);
    painter.alpha(alpha).rect(x, y, 1, 1);
    if (bright === 1) {
      painter
        .alpha(alpha * 0.4)
        .rect(x - 1, y, 3, 1)
        .rect(x, y - 1, 1, 3);
    }
  });
  painter.alpha(1);
}
