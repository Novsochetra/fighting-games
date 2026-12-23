import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BREAKABLE_KINDS, FALLING_PLANKS, FENCE } from '../../data/lake-hazards.js';
import { LAKE_PROP_SETS, LAKE_SPRITES } from '../../data/lake-sprites.js';
import { HURDLE } from '../../data/thorn-fences.js';
import { missionOf } from '../../sim/stage/mission.js';
import { plankDrop } from '../../sim/hazards/falling-planks.js';
import { cutOf } from '../../sim/hazards/sawn-spans.js';
import { drawBridgePlace } from './bridge-places.js';
import { drawLakeFrame, lakeSpriteOnScreen } from './lake-sprites.js';
import { drawSawCut, tremblingPlank } from './saw-cut.js';
import { sceneArt, spanArt } from './span-art.js';

const PLANK_FRAMES = { whole: 0, shaking: 1, falling: 2 };

function jolt(thing, tick) {
  if (thing.shake <= 0) {
    return 0;
  }

  return ((tick >> 1) & 1) * 2 - 1;
}

// a hurdle on a sheet of its own is whole on it, though it is half a fence as it is set down
function fenceFrame(fence, ownSheet) {
  if (fence.hits >= FENCE.hits) {
    return 2;
  }

  return fence.hits > (ownSheet ? FENCE.hits - HURDLE.blows : 0) ? 1 : 0;
}

// a road with a second sheet of stores draws every other thing of a kind from that, so two alike are
// never close together; one may name a sheet of its own (`sheet`)
function storesSheet(game, thing, names) {
  if (thing.sheet) {
    return thing.sheet;
  }

  const alike = game.breakables.filter(({ kind }) => kind === thing.kind);

  return names.stores && alike.indexOf(thing) % 2 ? names.stores : names.breakables;
}

function drawBreakables(context, sheets, { game, cameraX, names }) {
  for (const thing of game.breakables) {
    const name = storesSheet(game, thing, names);
    if (lakeSpriteOnScreen(name, thing.x, cameraX, VIEW_WIDTH)) {
      const frame = BREAKABLE_KINDS[thing.kind].frame + (thing.broken ? 1 : 0);
      const x = thing.x + jolt(thing, game.tickCount);
      drawLakeFrame(context, sheets, { name, frame, x, y: thing.y });
    }
  }
}

// a fence with another of its zone before it wears the `next` sheet of its kind, where there is one
function fenceArt(game, fence, kind) {
  const name = sceneArt(game, fence.x, kind);
  const { next } = LAKE_SPRITES[name];
  const isBefore = ({ x }) => x < fence.x && sceneArt(game, x, kind) === name;

  return next && game.fences.some(isBefore) ? next : name;
}

const propNames = (game) => LAKE_PROP_SETS[missionOf(game).lakeProps ?? 'lake'];

export function fenceSprite(game, fence) {
  const names = propNames(game);
  const ownSheet = fence.hurdle && names.hurdle;
  const name = ownSheet || fenceArt(game, fence, names.fence);
  const x = fence.x + jolt(fence, game.tickCount);
  const { y, facing } = fence;

  return { name, frame: fenceFrame(fence, ownSheet), x, y, facing };
}

function drawFences(context, sheets, { game, cameraX, fences }) {
  for (const sprite of fences.map((fence) => fenceSprite(game, fence))) {
    if (lakeSpriteOnScreen(sprite.name, sprite.x, cameraX, VIEW_WIDTH)) {
      drawLakeFrame(context, sheets, sprite);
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

function drawLyingBoards(painter, sheets, { plank, name }) {
  const frame = LAKE_SPRITES[name].lands?.frame;
  if (plank.lies !== undefined && frame !== undefined) {
    drawLakeFrame(painter.context, sheets, { name, frame, x: plank.x, y: plank.lies });
  }
}

function drawPlanks(painter, sheets, { game, cameraX, planks }) {
  const tick = game.tickCount;
  const near = (plank) => lakeSpriteOnScreen(planks, plank.x, cameraX, VIEW_WIDTH);
  for (const laid of (game.fallingPlanks ?? []).filter(near)) {
    const name = spanArt(game, laid, planks);
    const cut = cutOf(game, laid);
    const plank = tremblingPlank(laid, cut, tick);
    if (LAKE_SPRITES[name].places) {
      const { terrain } = game;
      drawBridgePlace(painter.context, sheets, { plank, name, tick, terrain });
    } else if (plank.state !== 'gone') {
      drawPlank(painter, sheets, { plank, tick, name });
    }

    drawLyingBoards(painter, sheets, { plank, name });
    drawSawCut(painter, plank, cut);
  }
}

export function drawLakeProps(painter, { game, sheets, cameraX }) {
  const names = propNames(game);
  const fences = game.fences.filter(({ hurdle }) => !hurdle);
  drawPlanks(painter, sheets, { game, cameraX, planks: names.planks });
  drawFences(painter.context, sheets, { game, cameraX, fences });
  drawBreakables(painter.context, sheets, { game, cameraX, names });
}

// they stand on the road, under its zones' light, or in a mission that asks (`propsInLight`) before
// it, as the fighters do; both planes are asked in turn, and one draws them
export function drawLakePropsOn(plane, painter, { game, view, backdrop, cameraX }) {
  if (plane === (backdrop?.propsInLight ? 'light' : 'road')) {
    drawLakeProps(painter, { game, sheets: view.lakeSheets, cameraX });
  }
}

// a hurdle is left where its bearer held it, on the road before the crates and covers he stood before
export function drawLeftHurdles(painter, { game, sheets, cameraX }) {
  const fences = game.fences.filter(({ hurdle }) => hurdle);
  drawFences(painter.context, sheets, { game, cameraX, fences });
}
