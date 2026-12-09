const isFiniteNumber = (value) => typeof value === 'number' && Number.isFinite(value);
const isWhole = (value, least) => Number.isInteger(value) && value >= least;
const isPlainObject = (value) =>
  typeof value === 'object' && value !== null && !Array.isArray(value);

function optionalProblems(item, where) {
  const numbers = ['y', 'depth'].filter((key) => key in item && !isFiniteNumber(item[key]));
  const problems = numbers.map((key) => `${where} has a ${key} that is not a number`);

  if ('props' in item && !isPlainObject(item.props)) {
    problems.push(`${where} has props that are not an object`);
  }

  if ('note' in item && typeof item.note !== 'string') {
    problems.push(`${where} has a note that is not text`);
  }

  return problems;
}

function itemProblems(item, where) {
  if (!isPlainObject(item)) {
    return [`${where} is not an object`];
  }

  const problems = optionalProblems(item, where);
  if (typeof item.kind !== 'string' || item.kind === '') {
    problems.push(`${where} has no kind`);
  }

  if (!isFiniteNumber(item.x)) {
    problems.push(`${where} has no x`);
  }

  return problems;
}

function sizeProblems(item, where) {
  const sizes = [
    ['width', true],
    ['height', false],
  ];

  return sizes
    .filter(
      ([key, needed]) => (needed || key in item) && !(isFiniteNumber(item[key]) && item[key] > 0),
    )
    .map(([key]) => `${where} has no ${key} above 0`);
}

function listOf(layer, key) {
  return Array.isArray(layer[key]) ? layer[key] : null;
}

function objectsProblems(layer, where) {
  const items = listOf(layer, 'items');

  return items
    ? items.flatMap((item, i) => itemProblems(item, `${where} item ${i}`))
    : [`${where} has no items`];
}

function regionsProblems(layer, where) {
  const items = listOf(layer, 'items');
  const regionProblems = (item, i) => {
    const at = `${where} item ${i}`;
    const problems = itemProblems(item, at);

    return isPlainObject(item) ? [...problems, ...sizeProblems(item, at)] : problems;
  };

  return items ? items.flatMap(regionProblems) : [`${where} has no items`];
}

function pathProblems(path, where) {
  const points = path?.points;
  if (!Array.isArray(points) || points.length < 4 || points.length % 2 !== 0) {
    return [`${where} needs points as x, height pairs, two at least`];
  }

  if (!points.every(isFiniteNumber)) {
    return [`${where} has a point that is not a number`];
  }

  const goesBack = points.some((value, i) => i % 2 === 0 && i > 0 && value < points[i - 2]);

  return goesBack ? [`${where} goes back on itself`] : [];
}

function groundProblems(layer, where) {
  const paths = listOf(layer, 'paths');

  return paths
    ? paths.flatMap((path, i) => pathProblems(path, `${where} path ${i}`))
    : [`${where} has no paths`];
}

function tilesProblems(layer, where) {
  const sizes = ['tileSize', 'columns', 'rows'].filter((key) => !isWhole(layer[key], 1));
  if (sizes.length > 0) {
    return sizes.map((key) => `${where} has no ${key} above 0`);
  }

  const data = listOf(layer, 'data');
  if (!data || data.length !== layer.columns * layer.rows) {
    return [`${where} needs one tile id for each of its ${layer.columns * layer.rows} cells`];
  }

  return data.every((tile) => isWhole(tile, 0)) ? [] : [`${where} has a tile id below 0`];
}

export const LAYER_PROBLEMS = {
  tiles: tilesProblems,
  ground: groundProblems,
  objects: objectsProblems,
  regions: regionsProblems,
};
