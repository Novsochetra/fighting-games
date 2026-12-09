// a prefab keeps its pieces from the left of the first one, so it stamps anywhere along a road
function leftOf(items, paths) {
  const xs = [...items.map((item) => item.x), ...paths.map((path) => path.points[0])];

  return xs.length > 0 ? Math.min(...xs) : 0;
}

const shiftPoints = (points, dx) => points.map((value, i) => (i % 2 === 0 ? value + dx : value));

export function makePrefab(map, { name, items = [], paths = [] }) {
  const picked = items.map(({ layer, index }) => ({
    layer,
    item: map.layers.find((found) => found.id === layer).items[index],
  }));
  const tracks = paths.map(({ layer, path }) => ({
    layer,
    points: map.layers.find((found) => found.id === layer).paths[path].points,
  }));
  const left = leftOf(
    picked.map((piece) => piece.item),
    tracks,
  );

  return {
    name,
    items: picked.map(({ layer, item }) => ({ layer, item: { ...item, x: item.x - left } })),
    paths: tracks.map(({ layer, points }) => ({ layer, points: shiftPoints(points, -left) })),
  };
}

export function stampPrefab(map, prefab, x) {
  const layers = map.layers.map((layer) => {
    const items = prefab.items.filter((piece) => piece.layer === layer.id);
    const paths = prefab.paths.filter((piece) => piece.layer === layer.id);
    if (items.length === 0 && paths.length === 0) {
      return layer;
    }

    return {
      ...layer,
      ...(layer.items && {
        items: [...layer.items, ...items.map((piece) => ({ ...piece.item, x: piece.item.x + x }))],
      }),
      ...(layer.paths && {
        paths: [
          ...layer.paths,
          ...paths.map((piece) => ({ points: shiftPoints(piece.points, x) })),
        ],
      }),
    };
  });

  return { ...map, layers };
}
