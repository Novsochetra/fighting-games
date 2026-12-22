import { VIEW_WIDTH } from '../../../config.js';
import { drawDropRings, drawGlintLine, drawWaderRings } from './water-rings.js';

const RIPPLE_EVERY = 11;
const GLINTS = [0.3, 0.72];
const SHIMMER = 40;

const standingIn = (game, effect) =>
  (game?.fighters ?? []).filter(
    (fighter) =>
      fighter.state !== 'ko' &&
      fighter.x - game.camera.x >= effect.from - effect.cameraLeft &&
      fighter.x - game.camera.x < effect.to - effect.cameraLeft,
  );

function drawBody(painter, { left, width, effect, colors }) {
  const [deep, under] = colors.cisternWater;
  painter
    .use(deep)
    .alpha(0.7)
    .rect(left, effect.surface + 2, width, effect.depth - 2);
  painter.use(under).alpha(0.8).rect(left, effect.surface, width, 2);
}

function drawSurface(painter, { left, width, effect, tick, colors }) {
  const [, , line, glint] = colors.cisternWater;
  const shift = Math.floor(tick / 12) % RIPPLE_EVERY;
  painter.use(line).alpha(0.9);
  for (let x = -shift; x < width; x += RIPPLE_EVERY) {
    painter.rect(left + Math.max(0, x), effect.surface, 6, 1);
  }

  painter.use(glint);
  GLINTS.forEach((share, i) => {
    painter
      .alpha(0.6 + 0.4 * Math.sin(tick * 0.08 + i * 2))
      .rect(Math.round(left + width * share), effect.surface, 2, 1);
  });
}

function drawShimmer(painter, { offset, effect, tick, colors }) {
  const [, , line] = colors.cisternWater;
  const breath = 0.18 + 0.08 * Math.sin(tick * 0.04);
  painter
    .use(line)
    .alpha(breath)
    .rect(offset - SHIMMER / 2, effect.surface + 1, SHIMMER, 4);
}

function drawRings(painter, { effect, tick, colors, game }) {
  const [, , , glint] = colors.cisternWater;
  const xs = standingIn(game, effect).map((fighter) => Math.round(fighter.x - game.camera.x));
  drawWaderRings(painter, { xs, surface: effect.surface, tick, color: glint });
}

export function drawWaterStrip(painter, { effect, tick, cameraX, colors, game }) {
  const left = Math.max(0, effect.from - cameraX);
  const right = Math.min(VIEW_WIDTH, effect.to - cameraX);
  if (right <= left) {
    return;
  }

  const width = right - left;
  drawBody(painter, { left, width, effect, colors });
  drawSurface(painter, { left, width, effect, tick, colors });

  const [, , , glint] = colors.cisternWater;
  drawGlintLine(painter, { left, width, surface: effect.surface, tick, color: glint });

  const drops = (effect.drops ?? []).map((offset) => offset - cameraX);
  drawDropRings(painter, { xs: drops, surface: effect.surface, tick, color: glint });

  if (effect.shimmer !== undefined) {
    drawShimmer(painter, { offset: effect.shimmer - cameraX, effect, tick, colors });
  }

  if (game) {
    drawRings(painter, { effect: { ...effect, cameraLeft: cameraX }, tick, colors, game });
  }

  painter.alpha(1);
}
