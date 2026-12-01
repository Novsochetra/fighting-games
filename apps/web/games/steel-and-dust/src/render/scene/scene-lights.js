// a lamp's halo is added onto what is behind it, so it lights the paint rather than covering it,
// and each one breathes on a beat of its own, the way a flame in a paper lantern does
const STRENGTH = 0.38;
const FLICKER = 0.18;
const RATE = 0.07;

export function lightStrength(tick, index) {
  return STRENGTH * (1 - FLICKER + FLICKER * Math.sin(tick * RATE + index * 1.7));
}

export function drawLights(context, { halo, lights, x, tick }) {
  if (!halo?.ready || !lights?.length) {
    return;
  }

  const { width, height } = halo.image;
  context.save();
  context.globalCompositeOperation = 'lighter';
  lights.forEach(([lightX, lightY], index) => {
    context.globalAlpha = lightStrength(tick, index);
    context.drawImage(
      halo.image,
      x + lightX - Math.round(width / 2),
      lightY - Math.round(height / 2),
    );
  });
  context.restore();
}
