import { VIEW_WIDTH } from '../../../config.js';

export function beamReach({ period }, tick) {
  return Math.cos((tick / period) * Math.PI * 2);
}

export function drawBeamSweep(painter, { effect, tick, cameraX, sprites }) {
  const piece = sprites?.[effect.sprite];
  const reach = beamReach(effect, tick);
  const apex = effect.x - cameraX * (effect.parallax ?? 1);
  if (
    !piece?.ready ||
    Math.abs(reach) < 0.05 ||
    apex < -piece.image.width ||
    apex > VIEW_WIDTH + piece.image.width
  ) {
    return;
  }

  const { context } = painter;
  const { width, height } = piece.image;
  context.save();
  context.imageSmoothingEnabled = false;
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = (effect.alpha ?? 1) * Math.abs(reach);
  context.translate(Math.round(apex), Math.round(effect.y));
  context.scale(reach, 1);
  context.drawImage(piece.image, 0, -Math.round(height / 2), width, height);
  context.restore();
}
