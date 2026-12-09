// every edit takes a map and gives a new one, leaving the old as it was for undo
function withLayer(map, id, change) {
  return { ...map, layers: map.layers.map((layer) => (layer.id === id ? change(layer) : layer)) };
}

const replaceAt = (list, index, value) => list.map((old, i) => (i === index ? value : old));

export function updateItem(map, { layer, index }, change) {
  return withLayer(map, layer, (found) => ({
    ...found,
    items: replaceAt(found.items, index, change(found.items[index])),
  }));
}

export function moveItems(map, refs, dx) {
  return refs.reduce(
    (moved, ref) => updateItem(moved, ref, (item) => ({ ...item, x: item.x + dx })),
    map,
  );
}

export function setItemProp(map, ref, { key, value }) {
  return updateItem(map, ref, (item) => ({ ...item, props: { ...item.props, [key]: value } }));
}

export function setItemField(map, ref, { key, value }) {
  return updateItem(map, ref, (item) => ({ ...item, [key]: value }));
}

export function addItem(map, layer, item) {
  return withLayer(map, layer, (found) => ({ ...found, items: [...found.items, item] }));
}

// removed from the end of each layer first, so the indexes still to go stay right
export function removeItems(map, refs) {
  const byIndexDown = [...refs].sort((first, second) => second.index - first.index);

  return byIndexDown.reduce(
    (left, { layer, index }) =>
      withLayer(left, layer, (found) => ({
        ...found,
        items: found.items.filter((_, i) => i !== index),
      })),
    map,
  );
}

function updatePath(map, { layer, path }, change) {
  return withLayer(map, layer, (found) => ({
    ...found,
    paths: replaceAt(found.paths, path, {
      ...found.paths[path],
      points: change(found.paths[path].points),
    }),
  }));
}

// a point keeps between its neighbours, as a path never goes back on itself
export function movePoint(map, ref, [x, height]) {
  return updatePath(map, ref, (points) => {
    const at = ref.point * 2;
    const before = at > 0 ? points[at - 2] : -Infinity;
    const after = at + 2 < points.length ? points[at + 2] : Infinity;
    const placed = [...points];
    placed[at] = Math.min(Math.max(x, before), after);
    placed[at + 1] = height;

    return placed;
  });
}

export function insertPoint(map, ref, [x, height]) {
  return updatePath(map, ref, (points) => {
    const at = ref.point * 2;

    return [...points.slice(0, at), x, height, ...points.slice(at)];
  });
}

export function removePoint(map, ref) {
  return updatePath(map, ref, (points) =>
    points.length > 4 ? points.filter((_, i) => Math.floor(i / 2) !== ref.point) : points,
  );
}

export function addPath(map, layer, points) {
  return withLayer(map, layer, (found) => ({ ...found, paths: [...found.paths, { points }] }));
}

export function removePath(map, { layer, path }) {
  return withLayer(map, layer, (found) => ({
    ...found,
    paths: found.paths.filter((_, i) => i !== path),
  }));
}
