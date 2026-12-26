import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawText } from '../text/draw-text.js';

export const PANEL = { top: 134, bottom: 104 };
const COMING = 7;
const LEAVING = 5;
const EDGE = 2;
const TITLE_Y = 58;

// 0 while the panel is off the side of the screen, 1 while it is fully in
export function panelIn({ since, length }) {
  const coming = Math.min(1, (since + 1) / COMING);
  const leaving = Math.min(1, Math.max(0, length - since) / LEAVING);

  return (1 - (1 - coming) ** 2) * leaving;
}

// the panel leans, so it is laid in rows one pixel narrower each
export function panelRows() {
  const steps = PANEL.top - PANEL.bottom;
  const edges = Array.from({ length: steps + 1 }, (_, i) => Math.round((VIEW_HEIGHT * i) / steps));

  return edges.slice(1).map((bottom, i) => ({
    y: edges[i],
    height: bottom - edges[i],
    width: PANEL.top - i,
  }));
}

function drawFace(painter, { image, sprite, left }) {
  const { frameWidth, frameHeight } = FX_SPRITES[sprite];
  const across = frameWidth / (PANEL.top * RENDER_SCALE);
  // the face is taller than the screen: its cap and chest go over the edges evenly
  const spare = (frameHeight - VIEW_HEIGHT * RENDER_SCALE * across) / 2;
  const scale = RENDER_SCALE * across;
  for (const { y, height, width } of panelRows()) {
    painter.context.drawImage(
      image,
      0,
      spare + y * scale,
      width * scale,
      height * scale,
      left,
      y,
      width,
      height,
    );
  }
}

function drawEdge(painter, { colors, left }) {
  for (const { y, height, width } of panelRows()) {
    painter.use(colors.edge).rect(left + width, y, EDGE, height);
    painter.use(colors.streak).rect(left + width + EDGE, y, 1, height);
  }
}

function drawTitle(painter, { hero, ult, colors, away }) {
  const x = PANEL.top + (VIEW_WIDTH - PANEL.top) / 2 + away * VIEW_WIDTH;
  drawText(painter, hero.name, { x, y: TITLE_Y, color: colors.edge, align: 'center' });
  drawText(painter, ult.name, {
    x,
    y: TITLE_Y + 10,
    color: colors.title,
    scale: 3,
    align: 'center',
  });
}

export function drawSidePanel(painter, { game, view, hero, ult, colors }) {
  const away = 1 - panelIn({ since: ult.intro - game.ultFreeze, length: ult.intro });
  const left = -Math.round(away * (PANEL.top + EDGE + 1));
  if (view.fxSheets.ready[ult.sidePanel]) {
    const image = view.fxSheets.images[ult.sidePanel];
    drawFace(painter, { image, sprite: ult.sidePanel, left });
    drawEdge(painter, { colors, left });
  }

  drawTitle(painter, { hero, ult, colors, away });
}
