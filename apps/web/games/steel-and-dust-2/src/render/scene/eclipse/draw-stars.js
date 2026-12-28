import { shareOver } from '../../../lib/math.js';
import { biteOf } from './sun-phase.js';

const RISE = 0.05;

// `from` is a bite
export const starShare = ({ from }, phase) => shareOver([from, from + RISE], biteOf(phase));

const twinkle = (index, tick) => 0.75 + 0.25 * Math.sin(tick * 0.035 + index * 2.1);

function drawPlanet(context, { x, y, large }, { colors, alpha }) {
  const [heart, body, ray] = colors.planet;
  const reach = large ? 3 : 2;
  const bar = (color, cover, box) => {
    context.globalAlpha = alpha * cover;
    context.fillStyle = color;
    context.fillRect(...box);
  };

  bar(ray, 0.7, [x - reach, y, reach * 2 + 1, 1]);
  bar(ray, 0.7, [x, y - reach, 1, reach * 2 + 1]);
  bar(body, 1, [x - 1, y - 1, 3, 3]);
  bar(heart, 1, [x - (large ? 1 : 0), y, large ? 3 : 1, 1]);
  bar(heart, 1, [x, y - (large ? 1 : 0), 1, large ? 3 : 1]);
}

// they stand still in the sky, as the sun does
export function drawStars(context, stars, { tick, phase, colors }) {
  stars.forEach((star, index) => {
    const share = starShare(star, phase);
    if (share <= 0) {
      return;
    }

    if (star.planet) {
      drawPlanet(context, star, { colors, alpha: share });

      return;
    }

    context.globalAlpha = share * twinkle(index, tick) * (star.bright ? 1 : 0.6);
    context.fillStyle = colors.star;
    context.fillRect(star.x, star.y, 1, 1);
  });
  context.globalAlpha = 1;
}
