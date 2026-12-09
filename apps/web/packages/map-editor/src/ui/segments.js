import { pairsOf } from '../../../map/src/map-layers.js';

function distanceToSegment([x, y], [fromX, fromY], [toX, toY]) {
  const length = (toX - fromX) ** 2 + (toY - fromY) ** 2;
  const along =
    length === 0 ? 0 : ((x - fromX) * (toX - fromX) + (y - fromY) * (toY - fromY)) / length;
  const clamped = Math.max(0, Math.min(1, along));

  return Math.hypot(x - (fromX + clamped * (toX - fromX)), y - (fromY + clamped * (toY - fromY)));
}

function nearSegment(corners, spot, reach) {
  for (let i = 1; i < corners.length; i++) {
    if (distanceToSegment(spot, corners[i - 1], corners[i]) <= reach) {
      return i;
    }
  }

  return -1;
}

// the ground path segment near a spot, named by the point a new one would be put in before
export function segmentAt(map, kit, spot, reach) {
  for (const layer of map.layers.filter((found) => found.type === 'ground')) {
    for (const [path, { points }] of layer.paths.entries()) {
      const corners = pairsOf(points).map(([x, height]) => [x, kit.world.baseline - height]);
      const point = nearSegment(corners, spot, reach);
      if (point !== -1) {
        return { layer: layer.id, path, point };
      }
    }
  }

  return null;
}
