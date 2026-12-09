// a 2.5D map's objects stand in depth lanes too; a strip under the side view shows them from above,
// back lane at its top, so an object's lane is seen and dragged as its x is
const LANE_PX = 16;
const GAP_PX = 24;
const MARK_PX = 8;

export const stripTop = (kit) => kit.world.height + GAP_PX;

export const stripHeight = (kit) => (kit.depth ? GAP_PX + kit.depth.lanes * LANE_PX : 0);

export const laneY = (kit, depth) => stripTop(kit) + (depth ?? 0) * LANE_PX + LANE_PX / 2;

export function laneAt(kit, y) {
  const lane = Math.floor((y - stripTop(kit)) / LANE_PX);

  return Math.min(Math.max(lane, 0), kit.depth.lanes - 1);
}

// a kit may give lanes only to some kinds, as a platformer's scenery has them and its coins do not
export const hasDepth = (kit, item) =>
  Boolean(kit.depth) && (kit.depth.kinds?.includes(item.kind) ?? true);

export const isInStrip = (kit, [, y]) => Boolean(kit.depth) && y >= stripTop(kit);

export function depthHit(map, kit, [x, y], reach) {
  const near = MARK_PX / 2 + reach;
  for (const layer of [...map.layers].reverse().filter((found) => found.type === 'objects')) {
    const index = layer.items.findIndex(
      (item) =>
        hasDepth(kit, item) &&
        Math.abs(item.x - x) <= near &&
        Math.abs(laneY(kit, item.depth) - y) <= near,
    );
    if (index !== -1) {
      return { type: 'item', layer: layer.id, index, strip: true };
    }
  }

  return null;
}

function drawLanes(context, { kit, palette, unit, span }) {
  context.fillStyle = palette.grid;
  for (let lane = 0; lane <= kit.depth.lanes; lane++) {
    context.fillRect(span.left, stripTop(kit) + lane * LANE_PX, span.right - span.left, unit);
  }
}

export function drawDepth(context, scene) {
  const { map, kit, selection, palette } = scene;
  if (!kit.depth) {
    return;
  }

  drawLanes(context, scene);
  for (const layer of map.layers.filter((found) => found.type === 'objects')) {
    layer.items.forEach((item, index) => {
      if (!hasDepth(kit, item)) {
        return;
      }

      const picked = selection.some((ref) => ref.layer === layer.id && ref.index === index);
      context.fillStyle = picked ? palette.selected : palette.object;
      context.fillRect(
        item.x - MARK_PX / 2,
        laneY(kit, item.depth) - MARK_PX / 2,
        MARK_PX,
        MARK_PX,
      );
    });
  }
}
