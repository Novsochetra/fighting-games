import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
import { clamp } from '../lib/math.js';
import { drawCombo } from './hud/combo.js';
import { drawUltCutIn } from './overlays/ult-cut-in.js';
import { createPainter } from './painter.js';
import { drawFight } from './render-frame.js';

// a demo is shown small, so it keeps to the part of the road its hero fights on
const CLOSE = { width: 256, height: 144, top: 60 };
const HERO_AT = 0.4;
const FOLLOW = 0.12;
const COMBO_UP = 24;

const FULL = { x: 0, y: 0, width: VIEW_WIDTH, height: VIEW_HEIGHT };

function createSurface(createCanvas, { width, height }) {
  const canvas = createCanvas(width * RENDER_SCALE, height * RENDER_SCALE);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;

  return { canvas, painter: createPainter(context, createCanvas) };
}

// a canvas of its own over the game's sheets and road, so a demo loads no more than its hero, and
// lets go of them with itself; the game's own hero stays the game's
export function createDemoView(view) {
  const { createCanvas } = view.loaders;

  return {
    ...view,
    ...createSurface(createCanvas, FULL),
    heroSheets: { ...view.heroSheets },
    heroKept: null,
    vignettes: {},
    mosaic: null,
    edgeCopy: null,
    close: { ...createSurface(createCanvas, CLOSE), x: 0 },
  };
}

const closeUpAt = ({ player, camera }) =>
  clamp(player.x - camera.x - CLOSE.width * HERO_AT, 0, VIEW_WIDTH - CLOSE.width);

function copyPart({ canvas, close }, { x, y, width, height }) {
  const { context } = close.painter;
  const part = [x, y, width, height].map((size) => Math.round(size) * RENDER_SCALE);

  context.setTransform(1, 0, 0, 1, 0, 0);
  context.globalAlpha = 1;
  context.drawImage(canvas, ...part, 0, 0, close.canvas.width, close.canvas.height);
}

function drawCloseUp(game, view) {
  const { close } = view;
  const target = closeUpAt(game);
  close.x = game.tickCount <= 1 ? target : close.x + (target - close.x) * FOLLOW;
  copyPart(view, { ...CLOSE, x: close.x, y: CLOSE.top });

  const left = (CLOSE.width - VIEW_WIDTH) * RENDER_SCALE;
  const up = -COMBO_UP * RENDER_SCALE;
  close.painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, left, up);
  drawCombo(close.painter, game);
}

export function drawDemo(game, view) {
  const { painter } = view;
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  painter.alpha(1);
  drawFight(game, view);

  if (game.ultFreeze > 0) {
    drawUltCutIn(painter, { game, view });
    copyPart(view, FULL);

    return;
  }

  drawCloseUp(game, view);
}
