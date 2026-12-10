import { drawGround, drawObjects, drawRegions } from './draw-layers.js';
import { regionBox } from './boxes.js';
import { drawDepth } from './depth-strip.js';
import { drawMarks } from './draw-marks.js';
import { drawTiles } from './draw-tiles.js';

const BAND_PX = 16;
const LABEL_PX = 11;

function drawGrid(context, { kit, palette, unit, span }) {
  const step = kit.screen.width;
  context.fillStyle = palette.grid;
  for (let x = Math.floor(span.left / step) * step; x <= span.right; x += step) {
    context.fillRect(x, 0, unit, kit.world.height);
  }

  context.fillStyle = palette.road;
  context.fillRect(span.left, kit.world.baseline, span.right - span.left, unit);
}

function drawLabels(context, { map, kit, palette, unit }) {
  context.font = `${LABEL_PX * unit}px ${palette.font}`;
  context.textBaseline = 'middle';
  context.fillStyle = palette.text;
  for (const layer of map.layers.filter((found) => found.type === 'regions')) {
    layer.items.forEach((item, index) => {
      const label = kit.kinds?.[item.kind]?.label?.(item, index) ?? item.kind;
      context.fillText(label, regionBox(kit, item).x + 4 * unit, (BAND_PX * unit) / 2);
    });
  }
}

// the box the player sees, slid along the road to check what fits on one screen
function drawFrame(context, { kit, palette, unit, frameX }) {
  context.lineWidth = 2 * unit;
  context.strokeStyle = palette.frame;
  context.strokeRect(frameX, 0, kit.screen.width, kit.screen.height);
}

export const bandHeight = (view) => BAND_PX / view.zoom;

// the kit's art may leave its own transform, alpha or smoothing set, which the boxes must not take on
function drawArt(context, { map, kit, index, span }) {
  context.save();
  kit.art.draw(context, { map, index, span });
  context.restore();
}

export function drawMap(context, { map, kit, view, palette, size, ...shown }) {
  const ratio = size.ratio ?? 1;
  const scale = view.zoom * ratio;
  context.setTransform(ratio, 0, 0, ratio, 0, 0);
  context.fillStyle = palette.backdrop;
  context.fillRect(0, 0, size.width, size.height);
  context.setTransform(scale, 0, 0, scale, -view.x * scale, -view.y * scale);

  const { selection, frameX = null, marks = [], index = 0 } = shown;
  const unit = 1 / view.zoom;
  const span = { left: view.x, right: view.x + size.width * unit };
  const art = Boolean(kit.art && shown.art);
  const scene = { map, kit, selection, palette, unit, span, band: bandHeight(view), frameX, art };

  if (art) {
    drawArt(context, { map, kit, index, span });
  }

  drawGrid(context, scene);
  drawRegions(context, scene);
  drawTiles(context, scene);
  drawGround(context, scene);
  drawObjects(context, scene);
  drawMarks(context, { marks, palette });
  drawDepth(context, scene);
  drawLabels(context, scene);
  if (frameX !== null) {
    drawFrame(context, scene);
  }
}
