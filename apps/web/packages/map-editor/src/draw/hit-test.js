import { pairsOf } from '../../../map/src/map-layers.js';
import { inBox, itemBox, regionBox } from './boxes.js';
import { depthHit, isInStrip } from './depth-strip.js';

// the topmost, drawn last; findLastIndex came only in Chrome 97, which the packages keep below
function lastIndexWhere(list, test) {
  for (let i = list.length - 1; i >= 0; i--) {
    if (test(list[i])) {
      return i;
    }
  }

  return -1;
}

function pointHit(map, kit, spot, reach) {
  for (const layer of map.layers.filter((found) => found.type === 'ground')) {
    for (const [path, { points }] of layer.paths.entries()) {
      const point = pairsOf(points).findIndex(
        ([x, height]) =>
          Math.abs(x - spot[0]) <= reach &&
          Math.abs(kit.world.baseline - height - spot[1]) <= reach,
      );
      if (point !== -1) {
        return { type: 'point', layer: layer.id, path, point };
      }
    }
  }

  return null;
}

function itemHit(map, kit, spot, band) {
  const layers = [...map.layers].reverse();
  for (const layer of layers.filter((found) => found.type === 'objects')) {
    const index = lastIndexWhere(layer.items, (item) => inBox(itemBox(map, kit, item), spot));
    if (index !== -1) {
      return { type: 'item', layer: layer.id, index };
    }
  }

  for (const layer of layers.filter((found) => found.type === 'regions')) {
    const index = lastIndexWhere(layer.items, (item) =>
      inBox({ ...regionBox(kit, item), height: band }, spot),
    );
    if (index !== -1) {
      return { type: 'item', layer: layer.id, index };
    }
  }

  return null;
}

// what lies under a spot in world px: a ground point first, then an object, then a region's band at
// its top (the rest of a region is open, so a drag there pans the map)
export function hitAt(map, kit, spot, { reach, band }) {
  if (isInStrip(kit, spot)) {
    return depthHit(map, kit, spot, reach);
  }

  return pointHit(map, kit, spot, reach) ?? itemHit(map, kit, spot, band);
}
