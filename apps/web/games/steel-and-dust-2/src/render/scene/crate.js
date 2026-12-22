import { COLORS } from '../../art/colors.js';
import { CRATE_COLORS as CRATE } from '../../art/scene-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { point } from '../painter.js';

// weathered boards in a frame with one brace, lit from the upper left, for a mission whose own crates
// look so (`crate` of its painted theme)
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

function drawCrate(painter, crate, look) {
  const x = Math.round(crate.x - 8);
  const y = crate.y - 15;
  if (look) {
    drawBoarded(painter, { x, y, look });
    return;
  }

  painter.use(COLORS.outline).rect(x - 1, y - 1, 18, 16);
  painter.use(CRATE.wood).rect(x, y, 16, 15);
  painter.use(CRATE.inner).rect(x + 1, y + 1, 14, 13);
  painter.use(CRATE.brace).line(point(x + 2, y + 2), point(x + 13, y + 12), 2);
  painter.use(CRATE.braceShade).line(point(x + 13, y + 2), point(x + 2, y + 12), 1);
  painter.use(CRATE.rim).rect(x, y, 16, 1);
  painter.use(CRATE.dark).rect(x, y + 7, 16, 1);
  for (const [dx, dy] of [
    [1, 1],
    [13, 1],
    [1, 12],
    [13, 12],
  ]) {
    painter.use(CRATE.dark).rect(x + dx, y + dy, 2, 2);
  }
}

export function drawCrates(painter, crates, cameraX, look = null) {
  for (const crate of crates) {
    if (!crate.broken && crate.x > cameraX - 20 && crate.x < cameraX + VIEW_WIDTH + 20) {
      drawCrate(painter, crate, look);
    }
  }
}
