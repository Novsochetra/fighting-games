import { RENDER_SCALE } from '../../config.js';
import { FX_SCALE, FX_SPRITES } from '../../data/fx-sprites.js';
import { createTintCache, frameSource } from '../fighters/tint.js';
import { filesIn, loadSheets } from '../load-sheets.js';

const DIRECTORY = 'assets/sprites/fx/';

export function loadFxSheets({ createImage, createCanvas, baseUrl }) {
  const sheets = loadSheets({ createImage, baseUrl }, filesIn(DIRECTORY, FX_SPRITES));

  return { ...sheets, tints: createTintCache(createCanvas) };
}

// a frame drawn `pixels` screen pixels to each of its own, grown with a boss or spreading, has its
// edges cut to whole screen pixels: one between two is smoothed
export const onScreenPixels = (value, pixels) => Math.round(value * pixels) / pixels;

// one frame of an effect strip with its anchor on (x, y); scale 1 is the hero sprites' density
export function drawFxFrame(painter, sheets, { name, frame, x, y, scale = 1, facing = 1, tint }) {
  if (!sheets.ready[name]) {
    return;
  }

  const { frameWidth, frameHeight, anchorX, anchorY } = FX_SPRITES[name];
  const source = frameSource(sheets.tints, {
    image: sheets.images[name],
    key: name,
    color: tint,
    sx: frame * frameWidth,
    sy: 0,
    width: frameWidth,
    height: frameHeight,
  });
  const size = scale * FX_SCALE;
  const pixels = size * RENDER_SCALE;
  const left = onScreenPixels(-anchorX, pixels);
  const top = onScreenPixels(-anchorY, pixels);
  const context = painter.context;
  context.save();
  context.translate(
    Math.round(x * RENDER_SCALE) / RENDER_SCALE,
    Math.round(y * RENDER_SCALE) / RENDER_SCALE,
  );
  context.scale(facing < 0 ? -size : size, size);
  context.drawImage(
    source.image,
    source.sx,
    source.sy,
    frameWidth,
    frameHeight,
    left,
    top,
    onScreenPixels(frameWidth - anchorX, pixels) - left,
    onScreenPixels(frameHeight - anchorY, pixels) - top,
  );
  context.restore();
}

export function drawFxLoop(painter, sheets, { name, time, ...at }) {
  const { frames, ticks } = FX_SPRITES[name];

  drawFxFrame(painter, sheets, { name, frame: Math.floor(time / ticks) % frames, ...at });
}

export function fxFrameAt(name, time) {
  const { frames, ticks } = FX_SPRITES[name];

  return Math.min(frames - 1, Math.floor(Math.max(0, time) / ticks));
}
