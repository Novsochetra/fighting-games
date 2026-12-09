import { pairsOf } from '../../../map/src/map-layers.js';

function heightOnPath(pairs, x) {
  let height = null;
  for (let i = 1; i < pairs.length; i++) {
    const [fromX, fromHeight] = pairs[i - 1];
    const [toX, toHeight] = pairs[i];
    if (x >= fromX && x <= toX) {
      height =
        toX === fromX
          ? toHeight
          : fromHeight + ((toHeight - fromHeight) * (x - fromX)) / (toX - fromX);
    }
  }

  return height;
}

// the height a ground layer gives a spot: the last path over it, as later paths are raised over
// earlier ones, or 0 for the open road
export function heightAt(layer, x) {
  const heights = (layer?.paths ?? []).map((path) => heightOnPath(pairsOf(path.points), x));
  const over = heights.filter((height) => height !== null);

  return over.length > 0 ? over[over.length - 1] : 0;
}
