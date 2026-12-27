import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { propPicture } from '../../data/prop-picture.js';
import { splitOf } from '../../sim/hazards/beaten-spans.js';
import { plankDrop } from '../../sim/hazards/falling-planks.js';
import { isStone } from './breaking/index.js';
import { crackFrame, drawStoneWarning, drawWoodWarning } from './breaking/stone-warning.js';
import { drawTornEnds } from './breaking/torn-ends.js';
import { drawBridgePlace } from './bridge-places.js';
import { drawLakeFrame, lakeSpriteOnScreen } from './lake-sprites.js';
import { spanArt } from './span-art.js';
import { drawSpanSplit, tremblingPlank } from './span-split.js';

const PLANK_FRAMES = { whole: 0, shaking: 1, falling: 2 };

// shaking planks blink red over their boards, like every floor about to give way
function drawPlankWarning(painter, { plank, width, tick }) {
  const progress = (plank.time + 1) / FALLING_PLANKS.shake;
  const x = plank.x - width / 2;

  painter.alpha(0.25 + 0.35 * progress * ((tick >> 2) & 1 ? 1 : 0.5));
  painter.use(COLORS.red).rect(x, plank.y - 3, width, 4);
  painter.use(FX_COLORS.dangerLight).rect(x, plank.y - 3, width, 1);
  painter.alpha(1);
}

// the sheet has boards of one length only, so a stretch of another is laid from them and cut to it;
// one of stones from its left end, so that it ends on a whole stone, the last one's edge with it
function drawBoards(context, sheets, { width, stone, ...frame }) {
  if (width === FALLING_PLANKS.width) {
    drawLakeFrame(context, sheets, frame);

    return;
  }

  const { x, y } = frame;
  const { frameHeight } = LAKE_SPRITES[frame.name];
  const count = Math.ceil(width / FALLING_PLANKS.width);
  const from = x - (stone ? width : count * FALLING_PLANKS.width) / 2;

  context.save();
  context.beginPath();
  context.rect(x - width / 2, y - frameHeight, width + (stone ? 1 : 0), frameHeight * 2);
  context.clip();
  for (let i = 0; i < count; i++) {
    drawLakeFrame(context, sheets, { ...frame, x: from + (i + 0.5) * FALLING_PLANKS.width });
  }

  context.restore();
}

function drawWarning(painter, { plank, width, tick, stone, cracks, terrain }) {
  if (stone) {
    drawStoneWarning(painter.context, { plank, width, terrain });
  } else if (cracks) {
    drawWoodWarning(painter.context, { plank, width, terrain });
  } else {
    drawPlankWarning(painter, { plank, width, tick });
  }
}

function drawPlank(painter, sheets, { plank, name, stone, cracks, tick, terrain }) {
  const width = plank.platform?.width ?? FALLING_PLANKS.width;
  const shaking = plank.state === 'shaking';
  const x = plank.x + (shaking ? ((tick >> 1) & 1) * 2 - 1 : 0);
  const y = plank.y + plankDrop(plank);
  const frame = shaking && !stone && cracks ? crackFrame(cracks, plank) : PLANK_FRAMES[plank.state];

  drawBoards(painter.context, sheets, { name, frame, x, y, width, stone });
  if (shaking) {
    drawWarning(painter, { plank, width, tick, stone, cracks, terrain });
  }
}

// stones that give way are in pieces at once (`breaking/`)
const isGone = ({ state }, stone) => state === 'gone' || (stone && state === 'falling');

function drawBoarding(painter, sheets, { plank, name, names, ...at }) {
  const stone = isStone(names, plank);
  if (LAKE_SPRITES[name].places) {
    drawBridgePlace(painter.context, sheets, { plank, name, ...at });
  } else if (!isGone(plank, stone)) {
    drawPlank(painter, sheets, { plank, name, stone, cracks: names.cracks, ...at });
  }
}

function drawLyingBoards(painter, sheets, { plank, name }) {
  const frame = LAKE_SPRITES[name].lands?.frame;
  if (plank.lies !== undefined && frame !== undefined) {
    drawLakeFrame(painter.context, sheets, { name, frame, x: plank.x, y: plank.lies });
  }
}

function drawStretch(painter, sheets, { game, laid, names, kind }) {
  const { tickCount: tick, terrain } = game;
  const name = spanArt(game, laid, kind);
  const split = splitOf(game, laid);
  const plank = tremblingPlank(laid, split, tick);

  drawBoarding(painter, sheets, { plank, name, names, tick, terrain });
  drawLyingBoards(painter, sheets, { plank, name });
  drawSpanSplit(painter, plank, split);
}

export function drawFallingPlanks(painter, sheets, { game, cameraX, names }) {
  const tick = game.tickCount;
  for (const laid of game.fallingPlanks ?? []) {
    drawTornEnds(painter.context, sheets, { plank: laid, name: names.torn, tick, cameraX });
    const kind = propPicture(names, 'planks', laid);
    if (lakeSpriteOnScreen(kind, laid.x, cameraX, VIEW_WIDTH)) {
      drawStretch(painter, sheets, { game, laid, names, kind });
    }
  }
}
