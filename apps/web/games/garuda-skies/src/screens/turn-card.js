import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';

// A phone held upright is too narrow for a cockpit: this asks for the other way, and waits.
export function drawTurnCard(pixels, time) {
  const { width, height } = pixels;
  pixels.box([0, 0, width, height], PAINT.night);
  const swing = Math.min(1, Math.max(0, Math.sin(time * 2) * 1.6 + 0.5)) * (Math.PI / 2);
  const [sine, cosine] = [Math.sin(swing), Math.cos(swing)];
  const [middleX, middleY] = [Math.round(width / 2), Math.round(height * 0.42)];
  const corner = (x, y) => [middleX + x * cosine - y * sine, middleY + x * sine + y * cosine];
  const corners = [corner(-26, -46), corner(26, -46), corner(26, 46), corner(-26, 46)];
  corners.forEach((from, i) => {
    const upto = corners[(i + 1) % 4];
    for (const shift of [0, 1, 2]) {
      pixels.line([from[0] + shift, from[1]], [upto[0] + shift, upto[1]], PAINT.orange);
    }
  });

  const place = { x: middleX, size: 2, align: 'center', color: PAINT.bone };
  write(pixels, 'Turn your phone', { ...place, y: middleY + 78 });
  write(pixels, 'to fly', { ...place, y: middleY + 98, color: PAINT.gold });
}
