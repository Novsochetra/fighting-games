export function layerOf(map, id) {
  return map.layers.find((layer) => layer.id === id) ?? null;
}

export function itemsOf(map, id) {
  return layerOf(map, id)?.items ?? [];
}

// a ground path keeps its points flat, [x, height, x, height…], as Tiled keeps its tiles, so a map
// file stays short enough to read
export function pairsOf(points) {
  const pairs = [];
  for (let i = 0; i + 1 < points.length; i += 2) {
    pairs.push([points[i], points[i + 1]]);
  }

  return pairs;
}

export function pathsOf(map, id) {
  return (layerOf(map, id)?.paths ?? []).map((path) => pairsOf(path.points));
}
