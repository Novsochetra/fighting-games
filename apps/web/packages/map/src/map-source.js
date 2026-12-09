const MAP_KEYS = ['format', 'version', 'kit', 'name', 'note', 'properties', 'layers'];
const LAYER_KEYS = ['id', 'type', 'note', 'tileSize', 'columns', 'rows', 'data', 'paths', 'items'];
const PATH_KEYS = ['note', 'points'];
const ITEM_KEYS = ['kind', 'x', 'y', 'depth', 'width', 'height', 'note', 'props'];

// the keys it knows in a fixed order and the rest after them as they came, so saving a map that
// did not change writes the same file and a change shows in a diff as only what moved
function ordered(value, keys) {
  const known = keys.filter((key) => key in value);
  const rest = Object.keys(value).filter((key) => !keys.includes(key));

  return Object.fromEntries([...known, ...rest].map((key) => [key, value[key]]));
}

function orderLayer(layer) {
  return ordered(
    {
      ...layer,
      ...(layer.paths && { paths: layer.paths.map((path) => ordered(path, PATH_KEYS)) }),
      ...(layer.items && { items: layer.items.map((item) => ordered(item, ITEM_KEYS)) }),
    },
    LAYER_KEYS,
  );
}

export function orderMap(map) {
  return ordered({ ...map, layers: map.layers.map(orderLayer) }, MAP_KEYS);
}

// a map is kept as a module rather than a .json file because a game's code keeps to ES2021, which
// has no JSON modules; the module still holds JSON alone, which a formatter then lays out
export function mapSource(map, exportName = 'MAP') {
  return `export const ${exportName} = ${JSON.stringify(orderMap(map))};\n`;
}
