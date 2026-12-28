import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { isPartOfWall, partOf, stoneFrame } from '../../sim/wall/stone-frames.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { enemySheetReady } from '../fighters/enemy-sheets.js';
import { enemyTintOf } from '../fighters/zone-tint.js';
import { WHOLE_SEAM, drawEyes, drawHalo, drawSeam, seamFrame } from './stone-light.js';

const HALF_WIDE = 40;
const TALL = 36;
const CARVED = ['wall', 0];
const HOLLOW = ['wall', 1];
const EYES_FROM = 0.72;

// how strong the light about him is in each part of his way: it grows with the seam, flares as he
// breaks free, and is there again as he comes home
const LIT = {
  seam: (share) => share,
  half: (share) => 1.7 - share,
  whole: (share) => 0.7 - share * 0.4,
  lean: (share) => 0.3 * (1 - share),
  flight: (share) => share * 0.8,
  settled: (share) => 1.4 * (1 - share),
};

// how much of the shape he left is filled again, in each part of his way home
const FILLED = {
  light: (share) => Math.max(0, share - 0.5) * 0.4,
  flight: (share) => 0.2 + share * 0.8,
  settled: () => 1,
};

function drawWaking(painter, sheets, { place, at, part }) {
  if (part.name === 'seam') {
    drawSeam(painter, sheets, { at, frame: seamFrame(part.share), strength: 1 });
    if (part.share > EYES_FROM) {
      drawEyes(painter, { place, share: (part.share - EYES_FROM) / (1 - EYES_FROM) });
    }

    return;
  }

  drawEnemyFrame(painter, sheets, { ...at, frame: stoneFrame(place.soldier) });
  if (part.name === 'half') {
    drawSeam(painter, sheets, { at, frame: WHOLE_SEAM, strength: 1 - part.share });
  }
}

function clipped(painter, { place, from, to }, draw) {
  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(place.x - HALF_WIDE, place.y - to, HALF_WIDE * 2, to - from);
  context.clip();
  draw();
  context.restore();
}

function drawFilling(painter, sheets, { place, at, part }) {
  const high = Math.round((FILLED[part.name]?.(part.share) ?? 0) * TALL);
  clipped(painter, { place, from: -4, to: high }, () =>
    drawEnemyFrame(painter, sheets, { ...at, frame: CARVED }),
  );

  if (part.name === 'settled') {
    painter.alpha((1 - part.share) * 0.8);
    drawEnemyFrame(painter, sheets, { ...at, frame: CARVED, tint: COLORS.seam });
    painter.alpha(1);
    drawSeam(painter, sheets, { at, frame: WHOLE_SEAM, strength: 1 - part.share });
  } else if (high > 0) {
    clipped(painter, { place, from: high, to: high + 2 }, () =>
      drawEnemyFrame(painter, sheets, { ...at, frame: CARVED, tint: COLORS.hot }),
    );
  }
}

const tinted = (painter, sheets, { at, frame, tint }) => {
  if (!tint) {
    return;
  }

  painter.context.save();
  painter.context.globalCompositeOperation = tint.blend ?? 'multiply';
  painter.alpha(tint.alpha);
  drawEnemyFrame(painter, sheets, { ...at, frame, tint: tint.color });
  painter.context.restore();
};

function drawPlace(painter, { game, view, place }) {
  const sheets = view.enemySheets;
  const { sprite } = ENEMY_TYPES[place.kind];
  const at = { id: sprite, x: place.x, y: place.y, facing: place.facing };
  const frame = place.state === 'asleep' || place.state === 'waking' ? CARVED : HOLLOW;
  drawEnemyFrame(painter, sheets, { ...at, frame });
  tinted(painter, sheets, { at, frame, tint: enemyTintOf(game, view, place) });

  const { soldier } = place;
  const part = soldier && partOf(soldier);
  if (!part) {
    return;
  }

  if (LIT[part.name]) {
    drawHalo(painter, place, LIT[part.name](part.share));
  }

  if (isPartOfWall(soldier)) {
    drawWaking(painter, sheets, { place, at, part });
  } else if (place.state === 'filling') {
    drawFilling(painter, sheets, { place, at, part });
  }
}

const inView = ({ x }, cameraX) => x > cameraX - HALF_WIDE && x < cameraX + VIEW_WIDTH + HALF_WIDE;

export function drawWallPlaces(painter, { game, view, cameraX }) {
  for (const place of game.wallPlaces ?? []) {
    const { sprite } = ENEMY_TYPES[place.kind];
    if (inView(place, cameraX) && enemySheetReady(view.enemySheets, sprite)) {
      drawPlace(painter, { game, view, place });
    }
  }
}
