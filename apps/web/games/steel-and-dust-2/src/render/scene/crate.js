import { COLORS } from '../../art/colors.js';
import { CRATE_COLORS as CRATE } from '../../art/scene-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { point } from '../painter.js';
import { drawLakeFrame } from './lake-sprites.js';
import { sceneAt } from './span-art.js';

// weathered boards in a frame with one brace, lit from the upper left, for a mission whose own crates
// look so (`crate` of its painted theme, with a `board`); one with colors only has the plain crate in them
function drawBoarded(painter, { x, y, look }) {
  painter
    .use(look.outline)
    .rect(x - 1, y, 18, 15)
    .rect(x, y - 1, 16, 1);
  painter.use(look.board).rect(x, y, 16, 15);

  painter.use(look.gap);
  for (const dx of [5, 8, 11]) {
    painter.rect(x + dx, y + 2, 1, 11);
  }

  painter.use(look.frame).line(point(x + 3, y + 11), point(x + 12, y + 2), 2);
  painter
    .rect(x, y, 16, 2)
    .rect(x, y + 13, 16, 2)
    .rect(x, y, 2, 15)
    .rect(x + 14, y, 2, 15);

  painter
    .use(look.lit)
    .rect(x, y, 14, 1)
    .rect(x, y + 1, 1, 12);
  painter
    .use(look.shade)
    .rect(x + 15, y + 1, 1, 14)
    .rect(x + 2, y + 14, 13, 1);
  painter.rect(x + 2, y + 2, 12, 1);

  painter.use(look.gap);
  for (const [dx, dy] of [
    [1, 1],
    [14, 1],
    [1, 13],
    [14, 13],
  ]) {
    painter.rect(x + dx, y + dy, 1, 1);
  }
}

function drawPlain(painter, { x, y, colors }) {
  painter.use(colors.outline ?? COLORS.outline).rect(x - 1, y - 1, 18, 16);
  painter.use(colors.wood).rect(x, y, 16, 15);
  painter.use(colors.inner).rect(x + 1, y + 1, 14, 13);
  painter.use(colors.brace).line(point(x + 2, y + 2), point(x + 13, y + 12), 2);
  painter.use(colors.braceShade).line(point(x + 13, y + 2), point(x + 2, y + 12), 1);
  painter.use(colors.rim).rect(x, y, 16, 1);
  painter.use(colors.dark).rect(x, y + 7, 16, 1);
  for (const [dx, dy] of [
    [1, 1],
    [13, 1],
    [1, 12],
    [13, 12],
  ]) {
    painter.use(colors.dark).rect(x + dx, y + dy, 2, 2);
  }
}

function drawPainted(painter, crate, { image }) {
  const left = Math.round(crate.x - image.width / 2);
  painter.context.drawImage(image, left, crate.y - image.height + 1);
}

function drawCrate(painter, crate, { look, art }) {
  if (art?.ready) {
    drawPainted(painter, crate, art);

    return;
  }

  const x = Math.round(crate.x - 8);
  const y = crate.y - 15;
  if (look?.board) {
    drawBoarded(painter, { x, y, look });
  } else {
    drawPlain(painter, { x, y, colors: { ...CRATE, ...look } });
  }
}

export const isSeen = ({ x }, cameraX) => x > cameraX - 20 && x < cameraX + VIEW_WIDTH + 20;

// a zone whose light its road's crates do not suit has a picture of its own (`sheets`, by scene), and
// a mission may bring one painted crate for all its zones (`art`, a piece of its dressing)
export function drawCrates(painter, crates, { cameraX, look = null, game, sheets, art }) {
  for (const crate of crates.filter((one) => !one.broken && isSeen(one, cameraX))) {
    const name = look?.sheets?.[sceneAt(game, crate.x)];
    if (sheets?.ready[name]) {
      drawLakeFrame(painter.context, sheets, { name, x: crate.x, y: crate.y });
    } else {
      drawCrate(painter, crate, { look, art });
    }
  }
}
