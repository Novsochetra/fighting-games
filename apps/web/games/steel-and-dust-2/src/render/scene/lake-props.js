import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BREAKABLE_KINDS, FALLING_PLANKS, FENCE } from '../../data/lake-hazards.js';
import { LAKE_PROP_SETS, LAKE_SPRITES } from '../../data/lake-sprites.js';
import { missionOf } from '../../sim/stage/mission.js';
import { plankDrop } from '../../sim/hazards/falling-planks.js';
import { drawBridgePlace } from './bridge-places.js';
import { drawLakeFrame, lakeSpriteOnScreen } from './lake-sprites.js';

const PLANK_FRAMES = { whole: 0, shaking: 1, falling: 2 };

function jolt(thing, tick) {
  if (thing.shake <= 0) {
    return 0;
  }

  return ((tick >> 1) & 1) * 2 - 1;
}

function fenceFrame(fence) {
  if (fence.hits >= FENCE.hits) {
    return 2;
  }

  return fence.hits > 0 ? 1 : 0;
}

function drawBreakables(context, sheets, { game, cameraX, names }) {
  const name = names.breakables;
  for (const thing of game.breakables) {
    if (lakeSpriteOnScreen(name, thing.x, cameraX, VIEW_WIDTH)) {
      const frame = BREAKABLE_KINDS[thing.kind].frame + (thing.broken ? 1 : 0);
      const x = thing.x + jolt(thing, game.tickCount);
      drawLakeFrame(context, sheets, { name, frame, x, y: thing.y });
    }
  }
}

function drawFences(context, sheets, { game, cameraX, names }) {
  const name = names.fence;
  for (const fence of game.fences) {
    if (lakeSpriteOnScreen(name, fence.x, cameraX, VIEW_WIDTH)) {
      const x = fence.x + jolt(fence, game.tickCount);
      drawLakeFrame(context, sheets, { name, frame: fenceFrame(fence), x, y: fence.y });
    }
  }
}

// shaking planks blink red over their boards, like every floor about to give way
function drawPlankWarning(painter, { plank, width, tick }) {
  const progress = (plank.time + 1) / FALLING_PLANKS.shake;
  const x = plank.x - width / 2;

  painter.alpha(0.25 + 0.35 * progress * ((tick >> 2) & 1 ? 1 : 0.5));
  painter.use(COLORS.red).rect(x, plank.y - 3, width, 4);
  painter.use(FX_COLORS.dangerLight).rect(x, plank.y - 3, width, 1);
  painter.alpha(1);
}

// the sheet has boards of one length only, so a stretch of another is laid from them and cut to it
function drawBoards(context, sheets, { width, ...frame }) {
  if (width === FALLING_PLANKS.width) {
    drawLakeFrame(context, sheets, frame);

    return;
  }

  const { x, y } = frame;
  const { frameHeight } = LAKE_SPRITES[frame.name];
  const count = Math.ceil(width / FALLING_PLANKS.width);

  context.save();
  context.beginPath();
  context.rect(x - width / 2, y - frameHeight, width, frameHeight * 2);
  context.clip();
  for (let i = 0; i < count; i++) {
    const middle = x + (i - (count - 1) / 2) * FALLING_PLANKS.width;
    drawLakeFrame(context, sheets, { ...frame, x: middle });
  }

  context.restore();
}

function drawPlank(painter, sheets, { plank, tick, name }) {
  const width = plank.platform?.width ?? FALLING_PLANKS.width;
  const shaking = plank.state === 'shaking';
  const x = plank.x + (shaking ? ((tick >> 1) & 1) * 2 - 1 : 0);
  const y = plank.y + plankDrop(plank);

  drawBoards(painter.context, sheets, { name, frame: PLANK_FRAMES[plank.state], x, y, width });
  if (shaking) {
    drawPlankWarning(painter, { plank, width, tick });
  }
}

function drawPlanks(painter, sheets, { game, cameraX, name }) {
  const tick = game.tickCount;
  const bridge = Boolean(LAKE_SPRITES[name].places);
  const near = (plank) => lakeSpriteOnScreen(name, plank.x, cameraX, VIEW_WIDTH);
  for (const plank of (game.fallingPlanks ?? []).filter(near)) {
    if (bridge) {
      const { terrain } = game;
      drawBridgePlace(painter.context, sheets, { plank, name, tick, terrain });
    } else if (plank.state !== 'gone') {
      drawPlank(painter, sheets, { plank, tick, name });
    }
  }
}

export function drawLakeProps(painter, { game, sheets, cameraX }) {
  const names = LAKE_PROP_SETS[missionOf(game).lakeProps ?? 'lake'];
  drawPlanks(painter, sheets, { game, cameraX, name: names.planks });
  drawFences(painter.context, sheets, { game, cameraX, names });
  drawBreakables(painter.context, sheets, { game, cameraX, names });
}

// they stand on the road, under its zones' light, or in a mission that asks (`propsInLight`) before
// it, as the fighters do; both planes are asked in turn, and one draws them
export function drawLakePropsOn(plane, painter, { game, view, backdrop, cameraX }) {
  if (plane === (backdrop?.propsInLight ? 'light' : 'road')) {
    drawLakeProps(painter, { game, sheets: view.lakeSheets, cameraX });
  }
}
