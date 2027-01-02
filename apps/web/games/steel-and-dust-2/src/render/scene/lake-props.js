import { VIEW_WIDTH } from '../../config.js';
import { breakableLook, ownSheet } from '../../data/breakable-looks.js';
import { FENCE } from '../../data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { propPicture } from '../../data/prop-picture.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawFallingPlanks } from './falling-planks.js';
import { drawLakeFrame, lakeSpriteOnScreen } from './lake-sprites.js';
import { sceneArt } from './span-art.js';

function jolt(thing, tick) {
  if (thing.shake <= 0) {
    return 0;
  }

  return ((tick >> 1) & 1) * 2 - 1;
}

const DOWN = 2;

// a fence found down as the road is set up again lies as it came to rest
function fallFrame({ fellAt = -Infinity }, { frames, held, down, tick }) {
  return Math.min(frames - 1, down + Math.floor((tick - fellAt) / held));
}

// before it is down it has a frame for each blow, as many as its sheet has
function fenceFrame(fence, { down = DOWN, ...fall }) {
  if (fence.hits >= FENCE.hits) {
    return fall.held ? fallFrame(fence, { ...fall, down }) : down;
  }

  return Math.min(fence.hits, down - 1);
}

// a road with a second sheet of stores draws every other thing of a kind from that, so two alike are
// never close together; one may have a sheet of its own
function storesSheet(game, thing, names) {
  const own = ownSheet(thing);
  if (own) {
    return own;
  }

  const alike = game.breakables.filter(({ kind }) => kind === thing.kind);

  return names.stores && alike.indexOf(thing) % 2 ? names.stores : names.breakables;
}

function drawBreakables(context, sheets, { game, cameraX, names }) {
  for (const [place, thing] of game.breakables.entries()) {
    const name = storesSheet(game, thing, names);
    if (lakeSpriteOnScreen(name, thing.x, cameraX, VIEW_WIDTH)) {
      const { whole, broken } = breakableLook(thing, place, names.wholes);
      const x = thing.x + jolt(thing, game.tickCount);
      drawLakeFrame(context, sheets, { name, frame: thing.broken ? broken : whole, x, y: thing.y });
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
  const { tickCount: tick } = game;
  const names = propNames(game);
  const name = fenceArt(game, fence, propPicture(names, 'fence', fence));
  const { frames } = LAKE_SPRITES[name];
  const frame = fenceFrame(fence, { frames, tick, ...names.falls?.[fence.look] });

  return { name, frame, x: fence.x + jolt(fence, tick), y: fence.y };
}

function drawFences(context, sheets, { game, cameraX }) {
  for (const sprite of game.fences.map((fence) => fenceSprite(game, fence))) {
    if (lakeSpriteOnScreen(sprite.name, sprite.x, cameraX, VIEW_WIDTH)) {
      drawLakeFrame(context, sheets, sprite);
    }
  }
}

export function drawLakeProps(painter, { game, sheets, cameraX }) {
  const names = propNames(game);
  drawFallingPlanks(painter, sheets, { game, cameraX, names });
  drawFences(painter.context, sheets, { game, cameraX });
  drawBreakables(painter.context, sheets, { game, cameraX, names });
}

// they stand on the road, under its zones' light, or in a mission that asks (`propsInLight`) before
// it, as the fighters do; both planes are asked in turn, and one draws them
export function drawLakePropsOn(plane, painter, { game, view, backdrop, cameraX }) {
  if (plane === (backdrop?.propsInLight ? 'light' : 'road')) {
    drawLakeProps(painter, { game, sheets: view.lakeSheets, cameraX });
  }
}
