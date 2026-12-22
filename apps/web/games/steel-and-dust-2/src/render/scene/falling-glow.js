export function drawFallingGlow(context, { block, fx, name, height }) {
  const glow = name && fx?.[name];
  if (!glow?.ready || block.state !== 'falling') {
    return;
  }

  const { image } = glow;

  context.save();
  context.globalCompositeOperation = 'lighter';
  context.drawImage(
    image,
    Math.round(block.x - image.width / 2),
    Math.round(block.y - height / 2 - image.height / 2),
  );
  context.restore();
}

const EMBERS = 7;

// the warning lays its light and embers on the floor, so the spot to leave reads on the ground
// even with the block over the screen's top
export function drawBurningWarning(painter, { block, fx, name, progress, look }) {
  const pool = name && fx?.[name];
  if (!pool?.ready || block.state !== 'warning') {
    return;
  }

  const { image } = pool;
  const { context } = painter;

  context.save();
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = 0.6 + 0.4 * progress;
  context.drawImage(image, Math.round(block.x - image.width / 2), block.floor - image.height + 4);
  context.restore();

  const top = Math.max(0, block.ceiling);
  const fall = Math.max(1, block.floor - top);
  for (let i = 0; i < EMBERS; i++) {
    const y = top + ((look.tick * 3 + i * 31) % fall);
    painter
      .alpha(0.9)
      .use(i % 2 ? look.colors.ring : look.colors.core)
      .rect(block.x - 7 + ((i * 5) % 14), Math.round(y), 1, 2);
  }

  painter.alpha(1);
}
