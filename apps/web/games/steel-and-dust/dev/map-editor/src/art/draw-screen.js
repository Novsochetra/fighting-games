import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { createPainter } from '../../../../src/render/painter.js';
import { backdropFor } from '../../../../src/render/scene/backdrop.js';
import { drawCrates } from '../../../../src/render/scene/crate.js';
import { drawGround } from '../../../../src/render/scene/ground.js';
import { drawMoats } from '../../../../src/render/scene/moats.js';
import { drawNestTrees } from '../../../../src/render/scene/nest-trees.js';
import {
  drawPaintedBackdrop,
  drawPaintedFronts,
} from '../../../../src/render/scene/painted-backdrop.js';
import { drawPlatforms } from '../../../../src/render/scene/platforms.js';
import { drawProps } from '../../../../src/render/scene/props/index.js';
import { drawOverheadProps, drawRoadProps } from '../../../../src/render/scene/road-props.js';
import { scenePalette } from '../../../../src/render/scene/scene-palette.js';
import { drawTrees } from '../../../../src/render/scene/trees.js';

// the editor's screens hold still: no shake, no zoom punch
function layerSetter(context) {
  const setLayer = (offsetX) =>
    context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, RENDER_SCALE * offsetX, 0);
  setLayer.shake = { x: 0, y: 0 };

  return setLayer;
}

function drawRoad(painter, { stage, view, backdrop, cameraX }) {
  const { mission, world } = stage;
  const palette = scenePalette(mission.theme);
  const { terrain } = world;
  const sheets = view.fxSheets;
  const glints = palette.ambient.glints;

  drawMoats(painter, { water: terrain.water, cameraX, tick: 0, glints, summons: [], sheets });
  drawGround(painter, { cameraX, colors: palette.ground, tick: 0, terrain, backdrop });
  drawProps(painter, { cameraX, props: mission.props, sheets: view.propSheets });
  drawTrees(painter, sheets, { trees: world.trees, cameraX });
  drawNestTrees(painter, sheets, { nests: world.nests, backdrop, cameraX });
  drawPlatforms(painter, { cameraX, terrain, sheets: view.platformSheets });
  drawCrates(painter, world.crates, cameraX);
  drawRoadProps(painter, { game: world, view, cameraX });
  drawOverheadProps(painter, { game: world, view, cameraX });
}

const pinned = (layer) => ({ ...layer, parallax: 1 });

// the screens are laid side by side, so each painted layer is pinned to the road: drifting at its
// own pace, a far layer would start over at every screen's edge and show the same hill twice
function pinnedBackdrop(backdrop) {
  return { ...backdrop, layers: backdrop.layers.map(pinned), fronts: backdrop.fronts.map(pinned) };
}

export function drawScreen(context, { stage, view, cameraX }) {
  const painter = createPainter(context, view.loaders.createCanvas);
  const setLayer = layerSetter(context);
  const backdrop = backdropFor(view, stage.mission.theme);
  const scene = { backdrop: pinnedBackdrop(backdrop), cameraX };

  context.imageSmoothingEnabled = false;
  setLayer(0);
  context.clearRect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  drawPaintedBackdrop(painter, setLayer, scene);

  setLayer(-cameraX);
  drawRoad(painter, { stage, view, backdrop, cameraX });
  drawPaintedFronts(painter, setLayer, scene);
}
