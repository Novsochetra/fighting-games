import { LAYER_PROBLEMS } from './layer-problems.js';
import { LAYER_TYPES, MAP_FORMAT, MAP_VERSION } from './map-format.js';

function headerProblems(map) {
  const problems = [];
  if (map.format !== MAP_FORMAT) {
    problems.push(`format is not ${MAP_FORMAT}`);
  }

  if (!Number.isInteger(map.version) || map.version < 1 || map.version > MAP_VERSION) {
    problems.push(`version is not a whole number from 1 to ${MAP_VERSION}`);
  }

  for (const key of ['kit', 'name']) {
    if (typeof map[key] !== 'string' || map[key] === '') {
      problems.push(`${key} is missing`);
    }
  }

  return problems;
}

function layerProblems(layer, seen) {
  if (typeof layer?.id !== 'string' || layer.id === '') {
    return ['a layer has no id'];
  }

  const where = `layer ${layer.id}`;
  if (seen.has(layer.id)) {
    return [`${where} is listed twice`];
  }

  seen.add(layer.id);

  return LAYER_TYPES.includes(layer.type)
    ? LAYER_PROBLEMS[layer.type](layer, where)
    : [`${where} has a type that is not one of ${LAYER_TYPES.join(', ')}`];
}

function kitLayerProblems(layer, kit) {
  const allowed = kit.layers[layer.id];
  if (!allowed) {
    return [`layer ${layer.id} is not one ${kit.id} reads`];
  }

  if (allowed.type !== layer.type) {
    return [`layer ${layer.id} should be ${allowed.type}, not ${layer.type}`];
  }

  const kinds = new Set(allowed.kinds ?? []);
  const strangers = (layer.items ?? []).filter((item) => !kinds.has(item.kind));

  return [...new Set(strangers.map((item) => item.kind))].map(
    (kind) => `layer ${layer.id} holds a ${kind}, which ${kit.id} has no kind for`,
  );
}

function kitProblems(map, kit) {
  if (map.kit !== kit.id) {
    return [`kit is ${map.kit}, not ${kit.id}`];
  }

  const layers = map.layers.flatMap((layer) => kitLayerProblems(layer, kit));

  return [...layers, ...(kit.problems?.(map) ?? [])];
}

export function mapProblems(map, kit = null) {
  if (typeof map !== 'object' || map === null) {
    return ['a map is an object'];
  }

  if (!Array.isArray(map.layers)) {
    return [...headerProblems(map), 'layers is not a list'];
  }

  const seen = new Set();
  const problems = [
    ...headerProblems(map),
    ...map.layers.flatMap((layer) => layerProblems(layer, seen)),
  ];

  return problems.length === 0 && kit ? kitProblems(map, kit) : problems;
}
